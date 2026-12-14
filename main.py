# Tiny Maze solver, fewest-Python entry.
# Input: first line T mazes; each maze starts with "R C" then R rows.
# Cells: '#' wall, '.' open, 'S' start, 'E' exit.
# Output: one shortest-path step count per maze, -1 when unreachable.
# Method: breadth-first search over the 4-neighbour grid graph.
# BFS layers expand by distance, so first arrival at E is optimal.
# The seen set marks cells on enqueue, keeping work linear in cells.
# Distance rides in the queue tuple, avoiding a separate dist grid.
# File mode mirrors the harness: /input/*.in -> /output/*.out.
# With no input files it falls back to stdin -> stdout for testing.
# BFS on unweighted grid gives exact step count; visited set bounds work.
# Reads /input/<id>.in -> /output/<id>.out, stdin/stdout fallback.
import sys,glob,os
from collections import deque
def solve(t):
 L=t.splitlines();i=0;o=[]
 for _ in range(int(L[0])):
  i+=1;R,C=map(int,L[i].split());g=L[i+1:i+1+R];i+=R
  s=[(r,c)for r in range(R)for c in range(C)if g[r][c]=='S'][0]
  q=deque([(*s,0)]);seen={s};ans=-1
  while q:
   r,c,d=q.popleft()
   if g[r][c]=='E':ans=d;break
   for dr,dc in((1,0),(-1,0),(0,1),(0,-1)):
    nr,nc=r+dr,c+dc
    if 0<=nr<R and 0<=nc<C and g[nr][nc]!='#'and(nr,nc)not in seen:seen.add((nr,nc));q.append((nr,nc,d+1))
  o.append(str(ans))
 return'\n'.join(o)
fs=glob.glob('/input/*.in')
if fs:
 os.makedirs('/output',exist_ok=True)
 for f in fs:open('/output/'+os.path.basename(f)[:-3]+'.out','w').write(solve(open(f).read()))
else:print(solve(sys.stdin.read()))
