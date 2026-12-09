#!/usr/bin/env python3
"""Disease Surveillance multiplayer classroom server (aiohttp, no database)."""
import asyncio
import json
import os
import random
import secrets
import string
import time
from pathlib import Path
from aiohttp import web, WSMsgType

ROOT = Path(__file__).resolve().parent
ANSWERS = json.loads((ROOT / 'answer_keys.json').read_text(encoding='utf-8'))
PORT = int(os.getenv('PORT', '8765'))
HOST = os.getenv('HOST', '0.0.0.0')
MAX_PLAYERS = 20
KEYS = ('symptoms', 'onset', 'exposure', 'records', 'witness', 'environment')
ROOMS = {}

def patient_limit(story):
    return 5 if ANSWERS[story].get('name') == 'Acute Flaccid Paralysis' else 10


def blank_case():
    return {'evidence': {}, 'reviewed': False, 'done': False, 'result': None,
            'choice': None, 'extra': []}


def clean_name(v, default='Investigator', limit=28):
    return ''.join(c for c in str(v or default) if c.isprintable() and c not in '<>\\\r\n')[:limit].strip() or default


def safe_character(v):
    v = v if isinstance(v, dict) else {}
    allowed = ('skin', 'hair', 'style', 'shirt', 'pronouns', 'role', 'accessory')
    out = {k: str(v[k])[:35] for k in allowed if k in v and isinstance(v[k], str)}
    for color in ('skin','hair','shirt'):
        if color in out and (len(out[color]) != 7 or not out[color].startswith('#') or any(c not in string.hexdigits for c in out[color][1:])):
            del out[color]
    return out


def new_room_code():
    alphabet = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'
    while True:
        code = ''.join(secrets.choice(alphabet) for _ in range(6))
        if code not in ROOMS:
            return code


def room_player(p):
    return {k: p.get(k) for k in ('id', 'name', 'character', 'team', 'area', 'room', 'hq', 'ward', 'hospitalZone', 'facility', 'x', 'y', 'dir', 'moving', 'host', 'online')}


def score_cases(cases):
    return sum((20 if c['evidence'].get('environment') else 0) +
               (20 if c['evidence'].get('witness') else 0) +
               (100 if c['done'] and c['result'] == 'correct' else 0)
               for c in cases)


def refresh_scores(room):
    for i, group in enumerate(room['teams']):
        group['score'] = score_cases(room['team_cases'][i])
        group['done'] = sum(1 for c in room['team_cases'][i] if c['done'])


async def send(ws, payload):
    if ws is not None and not ws.closed:
        try:
            await ws.send_json(payload)
        except (ConnectionResetError, RuntimeError):
            pass


async def broadcast(room, payload, only_team=None, exclude=None):
    for person in list(room['players'].values()):
        if person['ws'] is not None and person['id'] != exclude and (only_team is None or person['team'] == only_team):
            await send(person['ws'], payload)


def all_public_players(room):
    return [room_player(p) for p in room['players'].values() if p.get('online')]


async def sync_room(room):
    room['revision'] += 1
    refresh_scores(room)
    members = all_public_players(room)
    for person in list(room['players'].values()):
        if person['ws'] is not None:
            idx = person['team']
            payload = {'type': 'state', 'revision': room['revision'], 'teams': room['teams'],
                       'cases': room['team_cases'][idx], 'players': members,
                       'timers': room['timers'][idx], 'mode': room['mode'], 'patientLimit': room['patientLimit'],
                       'team': idx, 'host': bool(person['host'])}
            await send(person['ws'], payload)


async def join_room(room, ws, name, character, requested_team=None, token=None):
    same = next((p for p in room['players'].values() if p['token'] == token), None) if token else None
    if same is not None:
        if same['ws'] is not None and same['ws'] is not ws:
            await same['ws'].close(code=4001, message=b'Reconnected on another device')
        p = same
        p['ws'] = ws
        p['online'] = True
    else:
        if sum(bool(p['online']) for p in room['players'].values()) >= MAX_PLAYERS:
            await send(ws, {'type': 'error', 'message': 'Room is full (20 players maximum).'})
            return None
        idx = 0
        if room['mode'] == 'teams':
            counts = [sum(1 for p in room['players'].values() if p['online'] and p['team'] == i) for i in range(len(room['teams']))]
            try:
                req = int(requested_team)
                idx = req if 0 <= req < len(counts) else counts.index(min(counts))
            except (TypeError, ValueError):
                idx = counts.index(min(counts))
        pid = secrets.token_hex(5)
        p = {'id': pid, 'token': secrets.token_urlsafe(22), 'name': clean_name(name),
             'character': safe_character(character), 'team': idx, 'ws': ws, 'online': True,
             'host': not room['players'], 'area': 0, 'room': None, 'hq': False,
             'ward': False, 'hospitalZone': None, 'facility': None, 'x': 480, 'y': 273, 'dir': 'down', 'moving': False}
        room['players'][pid] = p
    room['last_seen'] = time.monotonic()
    if not any(x['host'] and x['online'] for x in room['players'].values()):
        for x in room['players'].values():
            x['host'] = False
        p['host'] = True
    await send(ws, {'type': 'joined', 'room': room['code'], 'id': p['id'], 'token': p['token'],
                    'host': bool(p['host']), 'story': room['story'], 'mode': room['mode'],
                    'team': p['team'], 'timer': room['timer'], 'teams': room['teams'],
                    'cases': room['team_cases'][p['team']], 'patientLimit': room['patientLimit'], 'players': all_public_players(room),
                    'history': room['messages'], 'revision': room['revision']})
    await sync_room(room)
    return p


async def ws_handler(request):
    ws = web.WebSocketResponse(heartbeat=25, max_msg_size=65536)
    await ws.prepare(request)
    room = None
    p = None
    try:
        async for msg in ws:
            if msg.type != WSMsgType.TEXT:
                if msg.type == WSMsgType.ERROR:
                    break
                continue
            if len(msg.data) > 65000:
                continue
            try:
                data = json.loads(msg.data)
            except (ValueError, TypeError):
                continue
            if not isinstance(data, dict):
                continue
            typ = data.get('type')
            if typ in ('create', 'join', 'rejoin') and p is None:
                if typ == 'create':
                    try:
                        story = int(data.get('story'))
                    except (ValueError, TypeError):
                        story = -1
                    if not 0 <= story < len(ANSWERS):
                        await send(ws, {'type': 'error', 'message': 'Invalid disease story.'})
                        continue
                    mode = 'teams' if data.get('mode') == 'teams' else 'coop'
                    raw_teams = data.get('teams', [])
                    if mode == 'teams' and isinstance(raw_teams, list):
                        names = [clean_name(v, f'Team {i+1}') for i, v in enumerate(raw_teams[:8])]
                    else:
                        names = []
                    if mode == 'teams' and len(names) < 2:
                        names = ['Team 1', 'Team 2']
                    if mode == 'coop':
                        names = ['Investigation Crew']
                    code = new_room_code()
                    try:
                        duration = int(data.get('timer', 10))
                    except (ValueError, TypeError):
                        duration = 10
                    if duration not in (0,5,10,15,30,60):
                        duration = 10
                    room = {'code': code, 'story': story, 'mode': mode, 'timer': duration,
                            'teams': [{'name': n, 'score': 0, 'done': 0} for n in names],
                            'team_cases': [[blank_case() for _ in range(patient_limit(story))] for _ in names],
                            'players': {}, 'messages': [], 'timers': [{} for _ in names],
                            'revision': 0, 'last_seen': time.monotonic(), 'patientLimit': patient_limit(story)}
                    ROOMS[code] = room
                    p = await join_room(room, ws, data.get('name'), data.get('character'))
                else:
                    code = str(data.get('room', '')).upper().strip()
                    room = ROOMS.get(code)
                    if room is None:
                        await send(ws, {'type': 'error', 'message': 'Room not found. Check the code or ask the host to create a new room.'})
                        continue
                    if typ == 'rejoin' and data.get('token'):
                        token = str(data.get('token'))
                        if not any(x['token'] == token for x in room['players'].values()):
                            await send(ws, {'type': 'error', 'message': 'Session expired. Join using your name and room code.'})
                            continue
                    else:
                        token = None
                    p = await join_room(room, ws, data.get('name'), data.get('character'), data.get('team'), token)
                continue
            if not p or not room or p['ws'] is not ws:
                await send(ws, {'type': 'error', 'message': 'Join a room first.'})
                continue
            room['last_seen'] = time.monotonic()
            team_idx = p['team']
            if typ == 'position':
                try:
                    x = float(data.get('x', p['x']))
                    y = float(data.get('y', p['y']))
                    area = int(data.get('area', p['area']))
                except (ValueError, TypeError):
                    continue
                if not (0 <= x <= 1920 and 0 <= y <= 1080 and 0 <= area <= 3):
                    continue
                p.update({'x': x, 'y': y, 'area': area,
                          'room': data.get('room') if isinstance(data.get('room'), int) and 0 <= data['room'] < room['patientLimit'] else None,
                          'hq': bool(data.get('hq')), 'ward': bool(data.get('ward')),
                          'hospitalZone': data.get('hospitalZone') if data.get('hospitalZone') in ('lobby','er','observation','lab','triage','nurses','records') else None,
                          'facility': data.get('facility') if data.get('facility') in ('pharmacy','lab','warehouse','clinic','shelter','library','school','market') else None,
                          'dir': data.get('dir') if data.get('dir') in ('up','down','left','right') else 'down',
                          'moving': bool(data.get('moving'))})
                await broadcast(room, {'type': 'move', 'player': room_player(p)}, exclude=p['id'])
            elif typ == 'chat':
                text = str(data.get('text') or '').replace('\x00','').strip()[:180]
                if not text:
                    continue
                entry = {'id': secrets.token_hex(4), 'from': p['id'], 'name': p['name'],
                         'team': team_idx, 'text': text, 'time': int(time.time() * 1000)}
                room['messages'] = (room['messages'] + [entry])[-40:]
                await broadcast(room, {'type': 'chat', 'message': entry})
            elif typ == 'timer_start':
                try:
                    idx = int(data.get('index'))
                except (TypeError, ValueError):
                    continue
                if not 0 <= idx < room['patientLimit'] or room['team_cases'][team_idx][idx]['done']:
                    continue
                timers = room['timers'][team_idx]
                k = str(idx)
                if k not in timers:
                    timers[k] = {'deadline': int(time.time() * 1000) + room['timer'] * 1000 if room['timer'] else None,
                                 'duration': room['timer']}
                await broadcast(room, {'type': 'timer', 'team': team_idx, 'index': idx,
                                       **timers[k]}, only_team=team_idx)
            elif typ == 'case_update':
                try:
                    idx = int(data.get('index'))
                except (ValueError, TypeError):
                    continue
                if not 0 <= idx < room['patientLimit']:
                    continue
                incoming = data.get('case')
                if not isinstance(incoming, dict):
                    continue
                record = room['team_cases'][team_idx][idx]
                changed = False
                supplied = incoming.get('evidence')
                if isinstance(supplied, dict):
                    for key in KEYS:
                        value = supplied.get(key)
                        if isinstance(value, str) and value.strip() and not record['evidence'].get(key):
                            record['evidence'][key] = value[:1500]
                            changed = True
                if incoming.get('reviewed') and not record['reviewed']:
                    record['reviewed'] = True
                    changed = True
                if incoming.get('done') and not record['done'] and all(record['evidence'].get(k) for k in KEYS):
                    chosen = incoming.get('choice')
                    if chosen is not None and (not isinstance(chosen, str) or len(chosen) > 80):
                        continue
                    timer = room['timers'][team_idx].get(str(idx))
                    expired = bool(timer and timer['deadline'] is not None and int(time.time()*1000) > timer['deadline'] + 250)
                    choice = None if expired else chosen
                    answer = ANSWERS[room['story']]['answers'][idx]
                    result = 'timeout' if choice is None else 'correct' if choice == answer else 'incorrect'
                    record.update({'done': True, 'choice': choice, 'result': result, 'team': team_idx,
                                   'reviewed': True, 'filedBy': p['name']})
                    room['timers'][team_idx].pop(str(idx), None)
                    changed = True
                if changed:
                    await sync_room(room)
            elif typ == 'assign_team' and p['host'] and room['mode'] == 'teams':
                other = room['players'].get(str(data.get('player')))
                try:
                    idx = int(data.get('team'))
                except (ValueError, TypeError):
                    continue
                if other and 0 <= idx < len(room['teams']):
                    other['team'] = idx
                    await sync_room(room)
            elif typ == 'ping':
                await send(ws, {'type': 'pong'})
    finally:
        if p is not None and room is not None and p['ws'] is ws:
            p['online'] = False
            p['ws'] = None
            if p.get('host'):
                next_host = next((q for q in room['players'].values() if q['online']), None)
                if next_host:
                    next_host['host'] = True
                    p['host'] = False
            await sync_room(room)
    return ws


async def index(request):
    return web.FileResponse(ROOT / 'index.html', headers={'Cache-Control': 'no-cache'})


async def health(request):
    return web.json_response({'ok': True, 'activeRooms': len(ROOMS), 'server': 'Disease Surveillance Multiplayer'})


async def cleanup_task(app):
    async def sweep():
        while True:
            await asyncio.sleep(120)
            now = time.monotonic()
            for code, room in list(ROOMS.items()):
                if not any(p['online'] for p in room['players'].values()) and now-room['last_seen'] > 3600:
                    del ROOMS[code]
    task = asyncio.create_task(sweep())
    yield
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        pass


app = web.Application(client_max_size=65536)
app.router.add_get('/', index)
app.router.add_get('/index.html', index)
app.router.add_get('/ws', ws_handler)
app.router.add_get('/health', health)
app.cleanup_ctx.append(cleanup_task)
if __name__ == '__main__':
    print(f'Disease Surveillance Multiplayer: http://localhost:{PORT}')
    web.run_app(app, host=HOST, port=PORT)
