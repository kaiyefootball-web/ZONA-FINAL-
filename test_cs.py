"""Teste local com clientes WebSocket. Execute python test_cs.py."""
import asyncio
from aiohttp.test_utils import TestClient, TestServer
import server

async def receive(ws,k):
    while True:
        m=await ws.receive_json(timeout=4)
        if m['k']==k or (k=='pong' and m['k']=='R'):return m

async def test(client,n):
    users=[]
    for i in range(2*n+1):
        w=await client.ws_connect('/ws')
        assert (await receive(w,'oi'))['cs']
        if not i:
            await w.send_json(dict(k='criar',op=dict(cs=True,lado=n)))
            code=(await receive(w,'sala'))['cod']
            await w.send_json(dict(k='comecar'))
            assert 'Complete' in (await receive(w,'erro'))['m']
        else:
            await w.send_json(dict(k='entrar',cod=code))
            if i==2*n:
                assert 'cheia' in (await receive(w,'erro'))['m']
                await w.close()
                break
            state=await receive(w,'sala')
        users.append(w)
    assert [p['time'] for p in state['js']]==[0,1]*n
    host=users[0]
    await host.send_json(dict(k='comecar'))
    for w in users:
        await receive(w,'vai')
        await w.send_json(dict(k='pronto'))
    r=server.rooms[code]
    for rd in range(1,5):
        assert (await receive(host,'r'))['n']==rd
        await receive(host,'iv')
        await host.send_json(dict(k='cp',t='gun',v=1))
        assert (await receive(host,'iv'))['g'][0]==1
        r.until=0
        await asyncio.sleep(.09)
        async def hit(target):
            r.players[0].next=0
            await host.send_json(dict(k='i',q=[[0,0,0,0,0,0,0,[['s',0,0,0,0,0,0,0,[[target,1]]]],0,[*r.players[0].pos[:3],0,0,0,rd]]]))
            await host.send_json(dict(k='ping',t=0))
            await receive(host,'pong')
        await hit(3)
        if n>1:assert r.players[2].hp==200
        for i in range(2,n*2+1,2):
            assert r.phase=='fight'
            for j in range(6):await hit(i)
        print(rd,r.phase,[p.hp for p in r.players])
        assert r.phase in ('interval','end')
        assert r.points==[rd,0]
        if rd<4:r.until=0
    assert (await receive(host,'fim'))['venceu']==0
    for w in users:await w.close()
    print(n,'x',n,'OK')
async def powers(client):
    a,b=[await client.ws_connect('/ws') for _ in range(2)]
    await a.send_json(dict(k='criar',op=dict(cs=True,lado=1)))
    code=(await receive(a,'sala'))['cod']
    await b.send_json(dict(k='entrar',cod=code))
    await receive(b,'sala')
    await a.send_json(dict(k='comecar'))
    for w in (a,b):
        await receive(w,'vai')
        await w.send_json(dict(k='pronto'))
    r=server.rooms[code]
    await receive(a,'r')
    p,t=r.players
    t.pos[:3]=p.pos[:3]
    r.until=0
    await asyncio.sleep(.1)
    async def frame(hero,flags=0,values=None,events=None):
        p.hero=hero
        p.power=-1000
        q=[16,0,0,0,0,0,[['power']],events or [],0,[*p.pos[:3],0,8,2,1],[flags,'',0,0,values]]
        await a.send_json(dict(k='i',q=[q]))
        await a.send_json(dict(k='ping',t=1))
        await receive(a,'pong')
        if flags:
            for _ in range(60):
                row=(await receive(b,'s'))['p'][0]
                if row[5]&flags and row[12]==values:break
            else:raise AssertionError('Efeito ausente')
    await frame(0,256,[0,2,.4,1])
    await frame(0,events=[['cut',2],['cut',2]])
    assert t.hp==150
    await frame(1,events=[['wall']])
    assert (await receive(b,'w'))['id']==1
    await frame(2,128)
    await frame(3,8192)
    await frame(4,events=[['light',2]])
    assert (await receive(b,'e'))['t']=='cego'
    await frame(5,512,[0,1,.5,1,0,0,0,0,0,0,0,0,10])
    await frame(6,1024,[0,1,1,'rasteira',.4,2],[['kick',2,'rasteira',2]])
    assert t.hp==139
    await a.close()
    await b.close()
    print('Jetpack e poderes OK')

async def weapons(client,mode):
    a,b=[await client.ws_connect('/ws') for _ in range(2)]
    await a.send_json(dict(k='criar',op=dict(cs=True,lado=1,itens=1)))
    code=(await receive(a,'sala'))['cod']
    r=server.rooms[code]
    await b.send_json(dict(k='entrar',cod=code))
    await receive(b,'sala')
    await receive(a,'sala')
    await a.send_json(dict(k='op',op=dict(cs=True,lado=1,itens=mode)))
    for w in (a,b):assert (await receive(w,'sala'))['op']['itens']==mode
    if mode==0:
        await b.send_json(dict(k='arm',v=[17,2,21]))
        assert (await receive(a,'sala'))['js'][1]['arm']==[17,2,21]
    await a.send_json(dict(k='comecar'))
    for w in (a,b):
        assert (await receive(w,'vai'))['op']['itens']==mode
        await w.send_json(dict(k='pronto'))
    assert (await receive(a,'r'))['s']==4
    if mode==2:assert len((await receive(a,'L'))['l'])==24
    inv=await receive(b,'iv')
    assert inv['it']==[1,0,1,0,0]
    assert inv['g']==([17,2,21] if mode==0 else [-1,-1,4])
    p,t=r.players
    r.until=0
    await asyncio.sleep(.1)
    async def event(c):
        q=[16,0,0,0,0,0,[c],[],0,[*p.pos[:3],0,0,p.slot,1]]
        await a.send_json(dict(k='i',q=[q]))
        await a.send_json(dict(k='ping',t=1))
        await receive(a,'pong')
    if mode==2:
        item=r.items[1]
        p.pos[:3]=item[2:5]
        await event(['T',1])
        assert item[1] in p.g and 1 not in r.items
        assert (await receive(b,'X'))['n']==1
    p.hp=60
    await event(['H',1])
    p.healing-=2.5
    await event(['kit'])
    assert p.hp==190 and p.kit==0
    x,y,z=p.pos[:3]
    t.pos[:3]=[x+9,y,z]
    await event(['grenade',.1,[x,y+1,z,10,1,0],[x+9,y+1,z]])
    await receive(b,'g')
    await receive(b,'G')
    assert p.nade==0 and t.hp==82
    await a.close()
    await b.close()
    print('Armas, kit e granada OK',mode)

async def main():
    walls=[[0,0,0,.1,3,4,1,0]]
    assert server.sheltered(walls,(-3,1,0),(3,1,0))
    assert not server.sheltered(walls,(-3,1,5),(3,1,5))
    assert not server.sheltered(walls,(-3,5,0),(3,5,0))
    assert len(server.COVER)==len(server.ARENAS)
    async with TestClient(TestServer(server.app)) as c:
        assert (await (await c.get('/fz')).json())['fz']
        assert b'FINAL' in await (await c.get('/')).read()
        for n in (1,2,3,4):await test(c,n)
        await powers(c)
        for mode in (0,2):await weapons(c,mode)
if __name__=='__main__':asyncio.run(main())
