from collections import deque
import pyautogui
import time

# ======================
# ① 地图 & 求解部分
# ======================

N = 8

obstacles = {
    (1,3),(1,4),(2,3),(2,4),
    (3,6),(4,2),(4,6),(5,4),(6,1),(7,5)
}

start = (4,4)

empty = set((r,c) for r in range(1,N+1) for c in range(1,N+1)
            if (r,c) not in obstacles)

dirs = {
    "U": (-1,0),
    "D": (1,0),
    "L": (0,-1),
    "R": (0,1)
}

def in_bounds(r,c):
    return 1 <= r <= N and 1 <= c <= N

def simulate(pos, d, visited):
    dr, dc = dirs[d]
    r, c = pos
    path = []

    while True:
        nr, nc = r + dr, c + dc
        if not in_bounds(nr,nc) or (nr,nc) in obstacles or (nr,nc) in visited:
            break
        r, c = nr, nc
        path.append((r,c))

    return (r,c), path

def is_connected(visited):
    remain = empty - visited
    if not remain:
        return True

    q = deque([next(iter(remain))])
    seen = set(q)

    while q:
        r,c = q.popleft()
        for dr,dc in dirs.values():
            nr,nc = r+dr, c+dc
            if (nr,nc) in remain and (nr,nc) not in seen:
                seen.add((nr,nc))
                q.append((nr,nc))

    return seen == remain

def dfs(pos, visited, path):
    if visited == empty:
        return path

    for d in dirs:
        end, new_cells = simulate(pos, d, visited)

        if not new_cells:
            continue

        new_visited = visited | set(new_cells)

        if not is_connected(new_visited):
            continue

        res = dfs(end, new_visited, path + [d])
        if res:
            return res

    return None

# 求解
visited = {start}
result = dfs(start, visited, [])

print("结果路径:", result)

# ======================
# ② 自动按键执行部分
# ======================

if result:
    key_map = {
        'U': 'w',
        'D': 's',
        'L': 'a',
        'R': 'd'
    }

    pyautogui.FAILSAFE = True

    print("👉 3秒后开始，请切到游戏窗口")
    time.sleep(3)

    for step in result:
        key = key_map[step]
        print("按键:", key)
        pyautogui.press(key)
        time.sleep(0.5)
else:
    print("❌ 没找到路径，无法执行")