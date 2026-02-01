
# ********************************************************************************************************************
import pygame
import subprocess
pygame.init()
screen= pygame.display.set_mode((700,600))
screen.fill((250,230,250))
pygame.display.set_caption("maze solver")
font = pygame.font.SysFont('CooperBlack',70)
line1 = font.render("AmazeD!", True, (220,20,60))
screen.blit(line1, (100, 10))
pygame.display.update()
# load button images
BFSimg=pygame.image.load('BFSimg.jpg').convert_alpha()
DFSimg=pygame.image.load('DFSimg.jpg').convert_alpha()
ASimg=pygame.image.load('AS2.jpg').convert_alpha()

screen= pygame.display.set_mode((700,600))

# button class
class Button():
	def __init__(self,x,y,image):
		self.image=image
		self.rect=self.image.get_rect()
		self.rect.topleft=(x,y)
		self.clicked= False

	def draw(self):
		action=False

		# get mouse pos
		pos = pygame.mouse.get_pos()
		
		# cheking mouse over click conditons
		if self.rect.collidepoint(pos):
			if pygame.mouse.get_pressed()[0]==1 and self.clicked== False:
				self.clicked=True
				action =True

		if pygame.mouse.get_pressed()[0]==0:
			self.clicked=False

		#draw button on screen
		screen.blit(self.image,(self.rect.x, self.rect.y))

		return action


# create button instance
BFSbutton=Button(100,100,BFSimg)
DFSbutton=Button(500,100,DFSimg)
ASbutton=Button(250,300,ASimg)

# Gameloop
run=True
while run==True:
	# screen color
	screen.fill((250,230,250))
	if BFSbutton.draw():
		cmd=" python BFSDemo.py"
		p=subprocess.Popen(cmd, shell=True)
		out,err=p.communicate()
		print(err)
		print(out)

	if DFSbutton.draw():
		cmd=" python DFSDemo.py"
		p=subprocess.Popen(cmd, shell=True)
		out,err=p.communicate()
		print(err)
		print(out)

	if ASbutton.draw():
		cmd=" python AstarDemo.py"
		p=subprocess.Popen(cmd, shell=True)
		out,err=p.communicate()
		print(err)
		print(out)	


	# for quit button
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			run=False

	# calling for display img
	# showpic("spaceship.png",250,500)
	pygame.display.update()


















# *******************************************************************************************************************
# New code for running all three alg together
# *******************************************************************************************************************

# import subprocess
# import time
# import multiprocessing




# def BFSbutton():
# 	cmd=" python BFSDemo.py"
# 	p=subprocess.Popen(cmd, shell=True)
# 	out,err=p.communicate()
# 	print(err)
# 	print(out)

# def DFSbutton():
# 	cmd=" python DFSDemo.py"
# 	p=subprocess.Popen(cmd, shell=True)
# 	out,err=p.communicate()
# 	print(err)
# 	print(out)

# def ASbutton():
# 	cmd=" python AstarDemo.py"
# 	p=subprocess.Popen(cmd, shell=True)
# 	out,err=p.communicate()
# 	print(err)
# 	print(out)	

# p1= multiprocessing.Process(target=BFSbutton,args=[])
# p2= multiprocessing.Process(target=DFSbutton,args=[])
# p3= multiprocessing.Process(target=ASbutton,args=[])

# if __name__=='__main__':
# 	p1.start()
# 	p2.start()
# 	p3.start()
# 	p1.join()
# 	p2.join()
# 	p3.join()


# *******************************************************************************************************************
# New code for saving customized maze in excel
# *******************************************************************************************************************
# import pygame
# import math
# from queue import PriorityQueue
# import openpyxl #import Workbook, load_workbook

# wb=openpyxl.load_workbook('trial.xlsx')
# ws=wb.active
# wb.save('trial.xlsx')


# WIDTH = 500
# WIN = pygame.display.set_mode((WIDTH, WIDTH))
# pygame.display.set_caption("A* Path Finding Algorithm")

# RED = (255, 0, 0)
# GREEN = (0, 255, 0)
# BLUE = (0, 255, 0)
# YELLOW = (255, 255, 0)
# WHITE = (255, 255, 255)
# BLACK = (0, 0, 0)
# PURPLE = (128, 0, 128)
# ORANGE = (255, 165 ,0)
# GREY = (128, 128, 128)
# TURQUOISE = (64, 224, 208)

# class Spot:
# 	def __init__(self, row, col, width, total_rows):
# 		self.row = row
# 		self.col = col
# 		self.x = row * width
# 		self.y = col * width
# 		self.color = WHITE
# 		self.neighbors = []
# 		self.width = width
# 		self.total_rows = total_rows

# 	def get_pos(self):
# 		return self.row, self.col

# 	def is_closed(self):
# 		return self.color == RED

# 	def is_open(self):
# 		return self.color == GREEN

# 	def is_barrier(self):
# 		return self.color == BLACK

# 	def is_start(self):
# 		return self.color == ORANGE

# 	def is_end(self):
# 		return self.color == TURQUOISE

# 	def reset(self):
# 		self.color = WHITE

# 	def make_start(self):
# 		self.color = ORANGE

# 	def make_closed(self):
# 		self.color = RED

# 	def make_open(self):
# 		self.color = GREEN

# 	def make_barrier(self):
# 		self.color = BLACK

# 	def make_end(self):
# 		self.color = TURQUOISE

# 	def make_path(self):
# 		self.color = PURPLE

# 	def draw(self, win):
# 		pygame.draw.rect(win, self.color, (self.x, self.y, self.width, self.width))

# 	def update_neighbors(self, grid):
# 		self.neighbors = []
# 		if self.row < self.total_rows - 1 and not grid[self.row + 1][self.col].is_barrier(): # DOWN
# 			self.neighbors.append(grid[self.row + 1][self.col])

# 		if self.row > 0 and not grid[self.row - 1][self.col].is_barrier(): # UP
# 			self.neighbors.append(grid[self.row - 1][self.col])

# 		if self.col < self.total_rows - 1 and not grid[self.row][self.col + 1].is_barrier(): # RIGHT
# 			self.neighbors.append(grid[self.row][self.col + 1])

# 		if self.col > 0 and not grid[self.row][self.col - 1].is_barrier(): # LEFT
# 			self.neighbors.append(grid[self.row][self.col - 1])

# 	def __lt__(self, other):
# 		return False


# def h(p1, p2):
# 	x1, y1 = p1
# 	x2, y2 = p2
# 	return abs(x1 - x2) + abs(y1 - y2)



# def make_grid(rows, width):
# 	grid = []
# 	gap = width // rows
# 	for i in range(rows):
# 		grid.append([])
# 		for j in range(rows):
# 			spot = Spot(i, j, gap, rows)
# 			grid[i].append(spot)

# 	return grid


# def draw_grid(win, rows, width):
# 	gap = width // rows
# 	for i in range(rows):
# 		pygame.draw.line(win, GREY, (0, i * gap), (width, i * gap))
# 		for j in range(rows):
# 			pygame.draw.line(win, GREY, (j * gap, 0), (j * gap, width))


# def draw(win, grid, rows, width):
# 	win.fill(WHITE)

# 	for row in grid:
# 		for spot in row:
# 			spot.draw(win)

# 	draw_grid(win, rows, width)
# 	pygame.display.update()


# def get_clicked_pos(pos, rows, width):
# 	gap = width // rows
# 	y, x = pos

# 	row = y // gap
# 	col = x // gap

# 	return row, col

# def alphabet(num):
# 	return chr(num+64)



# def main(win, width):
# 	ROWS = 10 #it cannot be greater than 26 
# 	grid = make_grid(ROWS, width)


# 	start = None
# 	end = None
# 	run = True

# 	while run:

# 		ws.delete_rows(idx=2, amount=ROWS)
# 		ws.delete_cols(idx=1, amount=ROWS)

# 		draw(win, grid, ROWS, width)
# 		for event in pygame.event.get():
# 			if event.type == pygame.QUIT:
# 				run = False

# 			grid[0][0].make_start()	
# 			grid[ROWS-1][ROWS-1].make_end()

# 			if pygame.mouse.get_pressed()[0]: # LEFT
# 				pos = pygame.mouse.get_pos()
# 				row, col = get_clicked_pos(pos, ROWS, width)
# 				spot = grid[row][col]
# 				if spot != end and spot != start:
# 					spot.make_barrier()
# 					ws[str(alphabet(col))+str(row)]=1
# 				wb.save('trial.xlsx')


# 			# 	if event.type == pygame.KEYDOWN:
# 			# 	if event.key == pygame.K_SPACE and start and end:
# 			# 		for row in grid:
# 			# 			for spot in row:
# 			# 				if grid[row][spot].color=="Black":
# 			# 					pygame.quit
# 							# if grid[self.row][self.spot].is_barrier():
# 							# 	ws['B2']="Black"
# 							# 	wb.save('trial.xlsx')




# 	pygame.quit()

# main(WIN, WIDTH)
















