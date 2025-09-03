import pygame
#Tạo lớp Alien kế thừa từ lớp Sprite của Pygame
class Alien(pygame.sprite.Sprite):
	#khởi tạo tham số
	def __init__(self,color,x,y):
		#file cha của sprite
		super().__init__()
		#đường dẫn đến file png
		file_path = '../graphics/' + color + '.png'
		#load hình ảnh
		self.image = pygame.image.load(file_path).convert_alpha()
		#Tạo hình chữ nhật (Rect) bao quanh hình ảnh,Đặt vị trí góc trên-trái của hình chữ nhật tại tọa độ (x, y)
		self.rect = self.image.get_rect(topleft = (x,y))
#tính điểm bằng câu lệnh
		if color == 'red': self.value = 100
		elif color == 'green': self.value = 200
		else: self.value = 300
#di chuyển trong game (có thể thêm speed,animation,hoặc xuống)
	def update(self,direction):
		self.rect.x += direction
#lớp extra kế thừa từ file sprite
class Extra(pygame.sprite.Sprite):
	#xác định postion và màn hình
	def __init__(self,side,screen_width):
		#lớp cha extra
		super().__init__()
		#load images
		self.image = pygame.image.load('../graphics/extra.png').convert_alpha()

		#xác định vị trí xuất hiện và hướng di chuyển của kẻ địch đặc biệt
		if side == 'right':
			x = screen_width + 50
			self.speed = - 3
		else:
			x = -50
			self.speed = 3
#cập nhật vị trí hiện tai
		self.rect = self.image.get_rect(topleft = (x,80))
#cách di chuyển của extra
	def update(self):
		self.rect.x += self.speed