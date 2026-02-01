import pygame
import math
import queue 

WIDTH = 650
WIN = pygame.display.set_mode((WIDTH, WIDTH))
pygame.display.set_caption("A* Path Finding Algorithm")

RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 255, 0)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
PURPLE = (128, 0, 128)
ORANGE = (255, 165 ,0)
GREY = (128, 128, 128)
TURQUOISE = (64, 224, 208)

#Graph Functions************************************************************************************************************** 
def  addnodes(G,nodes):
    for i in nodes:
        G[i]=[]
    return G
#print(addnodes(G,nodes))

def addEdges(G, edges, directed):
    if directed==True:
        for j in edges:
            G[j[0]].append((j[1],j[2]))
    else:
        for j in edges:
            G[j[0]].append((j[1],j[2]))
            G[j[1]].append((j[0],j[2]))
    return G

def listOfNodes(G):
    l=[]
    for k in G.keys():
        l.append(k)

    return(l)
#print(listOfNodes(G))

def listOfEdges(G, directed):
    l=[]
    if directed==False:
        for j in G:
            for k in G[j]:
                if ((j,k[0],k[1]) not in l) and ((k[0],j,k[1]) not in l):
                    l.append((j,k[0],k[1]))
    else:
        for j in G:
            for k in G[j]:
                l.append((j,k[0],k[1]))        
    return(l)
#print(listOfEdges(G, True))

def printIn_OutDegree(G):
    l=[]
    nl=[]
    for i in G:
        nl.append(len(G[i]))
    for i in G:
        c=0
        for j in G:
            for k in G[j]:
                if k[0]==i:
                    c+=1
        l.append(c)        
    c=0
    for  h in G:
        print(h,"=>", "In-Degree:",l[c],",","Out-Degree:",nl[c])
        c+=1
#(printIn_OutDegree(G))


def printDegree(G):
    for i in G:
        print(i,"=>",len(G[i]))
#printDegree(G)


def getNeighbors(G, node):
    l=[]
    for k in G[node]:
        l.append(k[0])
    return l


#print(getNeighbors(G, 5))


def getInNeighbours(G, node):
    l=[]
    for j in G:
        for k in G[j]:
            if k[0]==node:
                l.append(j)
    return(l)

#print(getInNeighbours(G, 2))



def getOutNeighbours(G, node):
    l=[]
    for k in G[node]:
        l.append(k[0])
    return l

    
#print(getOutNeighbours(G, 5))


def getNearestNeighbor(G, node):
    l=G[node]
    l=sorted(l, key=lambda x:x[1])
    v=l[0][1]
    y=[]
    for k in l:
        if k[1]==v:
            y.append(k[0])
    return(y)    
    
    

#print(getNearestNeighbor(G, 0))


def isNeighbor(G, Node1, Node2):
    for k in G[Node1]:
        if k[0]==Node2: return True

    return False    
#print(isNeighbor(G, 4, 3))


def removeNode(G, node):
    del(G[node])
    
    for k in G:
        for j in G[k]:
            if j[0]==node:
                #print(k)
                #print(j)
                #print(G[0].index(j))
                del G[k][G[k].index(j)]
    
    return G

#G = removeNode(G, 1)

#print(G)

def removeNodes(G, nodes):
    for l in nodes:
        del(G[l])

    for k in G:            
        r=0
        for i in range(len(G[k])):
            if G[k][i-r][0] in nodes:
                G[k].pop(i-r)
                r+=1
    return G


#G = removeNodes(G, [1, 2])
#print(G)


def DisplayGraph(G):
    for k in G:
        print(str(k)+":",G[k])

#DisplayGraph(G)


def display_adj_matrix(G):
    ml=[]
    for i in G:
        l=[]
        c=[]
        for j in G[i]:
            c.append(j[0])
            
        for k in G:
            if k in c:
                l.append(1)
            else:
                l.append(0) 
        ml.append(l)

    print(ml)
    
#display_adj_matrix(G)

def enqueue(q,e):
    q.append(e)
def dequeue(q):
    return q.pop(0)
def top(q):
    return q[0]
def isempty(q):
    if len(q)==0: return True
    else: return False

def push(st,e):
    st.append(e)
def pop(st):
    return st.pop()
def top(st):
    return st[-1]
def isempty(st):
    if len(st)==0: return True
    else: return False    

#Graph Functions End************************************************************************************************************** 

class Spot:
	def __init__(self, row, col, width, total_rows):
		self.row = row
		self.col = col
		self.x = row * width
		self.y = col * width
		self.color = WHITE
		self.neighbors = []
		self.width = width
		self.total_rows = total_rows

	def get_pos(self):
		return self.row, self.col

	def is_closed(self):
		return self.color == RED

	def is_open(self):
		return self.color == GREEN

	def is_barrier(self):
		return self.color == BLACK

	def is_start(self):
		return self.color == ORANGE

	def is_end(self):
		return self.color == TURQUOISE

	def reset(self):
		self.color = WHITE

	def make_start(self):
		self.color = ORANGE

	def make_closed(self):
		self.color = RED

	def make_open(self):
		self.color = GREEN

	def make_barrier(self):
		self.color = BLACK

	def make_end(self):
		self.color = TURQUOISE

	def make_path(self):
		self.color = PURPLE

	def draw(self, win):
		pygame.draw.rect(win, self.color, (self.x, self.y, self.width, self.width))

	def update_neighbors(self, grid):
		self.neighbors = []
		if self.row < self.total_rows - 1 and not grid[self.row + 1][self.col].is_barrier(): # DOWN
			self.neighbors.append(grid[self.row + 1][self.col])

		if self.row > 0 and not grid[self.row - 1][self.col].is_barrier(): # UP
			self.neighbors.append(grid[self.row - 1][self.col])

		if self.col < self.total_rows - 1 and not grid[self.row][self.col + 1].is_barrier(): # RIGHT
			self.neighbors.append(grid[self.row][self.col + 1])

		if self.col > 0 and not grid[self.row][self.col - 1].is_barrier(): # LEFT
			self.neighbors.append(grid[self.row][self.col - 1])

	def __lt__(self, other):
		return False


def h(p1, p2):
	x1, y1 = p1
	x2, y2 = p2
	return abs(x1 - x2) + abs(y1 - y2)


def reconstruct_path(came_from, current, draw):
	while current in came_from:
		current = came_from[current]
		current.make_path()
		draw()

def algorithm(draw, grid, start, end):
	open_set = [start]
	came_from = {}
	open_set_hash = []

    
	while isempty(open_set)==False:
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				pygame.quit()

		current = pop(open_set)
		open_set_hash.append(current)

		if current==end:
			reconstruct_path(came_from, end, draw)
			end.make_end()
			return True
	

		for neighbor in current.neighbors:
			if neighbor not in open_set_hash:
				push(open_set,neighbor)
				came_from[neighbor] = current
				neighbor.make_open()


		draw()

		if current != start:
			current.make_closed()

	return False


def make_grid(rows, width):
	grid = []
	gap = width // rows
	for i in range(rows):
		grid.append([])
		for j in range(rows):
			spot = Spot(i, j, gap, rows)
			grid[i].append(spot)

	return grid


def draw_grid(win, rows, width):
	gap = width // rows
	for i in range(rows):
		pygame.draw.line(win, GREY, (0, i * gap), (width, i * gap))
		for j in range(rows):
			pygame.draw.line(win, GREY, (j * gap, 0), (j * gap, width))


def draw(win, grid, rows, width):
	win.fill(WHITE)

	for row in grid:
		for spot in row:
			spot.draw(win)

	draw_grid(win, rows, width)
	pygame.display.update()


def get_clicked_pos(pos, rows, width):
	gap = width // rows
	y, x = pos

	row = y // gap
	col = x // gap

	return row, col


def main(win, width):
	ROWS = 10
	grid = make_grid(ROWS, width)

	start = None
	end = None

	run = True
	while run:
		draw(win, grid, ROWS, width)
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				run = False

			if pygame.mouse.get_pressed()[0]: # LEFT
				pos = pygame.mouse.get_pos()
				row, col = get_clicked_pos(pos, ROWS, width)
				spot = grid[row][col]
				if not start and spot != end:
					start = spot
					start.make_start()

				elif not end and spot != start:
					end = spot
					end.make_end()

				elif spot != end and spot != start:
					spot.make_barrier()

			elif pygame.mouse.get_pressed()[2]: # RIGHT
				pos = pygame.mouse.get_pos()
				row, col = get_clicked_pos(pos, ROWS, width)
				spot = grid[row][col]
				spot.reset()
				if spot == start:
					start = None
				elif spot == end:
					end = None

			if event.type == pygame.KEYDOWN:
				if event.key == pygame.K_SPACE and start and end:
					for row in grid:
						for spot in row:
							spot.update_neighbors(grid)

					algorithm(lambda: draw(win, grid, ROWS, width), grid, start, end)

				if event.key == pygame.K_c:
					start = None
					end = None
					grid = make_grid(ROWS, width)

	pygame.quit()

main(WIN, WIDTH)