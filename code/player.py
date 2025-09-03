import pygame 
from laser import Laser
#import file sprite
class Player(pygame.sprite.Sprite):
	#set vị trí ban đầu, giới hạn player,speed frame
	def __init__(self,pos,constraint,speed):
		super().__init__()
		#load images player = url
		self.image = pygame.image.load('../graphics/player.png').convert_alpha()
		#postion
		self.rect = self.image.get_rect(midbottom = pos)
		#speed
		self.speed = speed
		#giới hạn màn hình
		self.max_x_constraint = constraint
		#gun setting
		self.ready = True
		self.laser_time = 0
		self.laser_cooldown = 400

		self.lasers = pygame.sprite.Group()
#import sound laser
		self.laser_sound = pygame.mixer.Sound('../audio/laser.wav')
		self.laser_sound.set_volume(0.5)
#set key move
	def get_input(self):
		keys = pygame.key.get_pressed()

		if keys[pygame.K_d]:  # D for right
			self.rect.x += self.speed
		elif keys[pygame.K_a]:  # A for left
			self.rect.x -= self.speed
#Set attack key
		mouse_buttons = pygame.mouse.get_pressed()
		if mouse_buttons[0] and self.ready:  # 0 is left mouse button
			self.shoot_laser()
			self.ready = False
			self.laser_time = pygame.time.get_ticks()
			self.laser_sound.play()

	def recharge(self):
		# Kiểm tra nếu nhân vật chưa sẵn sàng bắn (self.ready = False)
		if not self.ready:
			# Lấy thời gian hiện tại
			current_time = pygame.time.get_ticks()
			# Kiểm tra nếu thời gian hiện tại trừ thời gian bắn lần cuối (self.laser_time)
			# lớn hơn hoặc bằng thời gian hồi chiêu (self.laser_cooldown)
			if current_time - self.laser_time >= self.laser_cooldown:
				# Đặt trạng thái sẵn sàng bắn lại thành True
				self.ready = True
#Giới hạn di chuyển của nhân vật trong phạm vi màn hình
	def constraint(self):
		if self.rect.left <= 0:
			self.rect.left = 0
		if self.rect.right >= self.max_x_constraint:
			self.rect.right = self.max_x_constraint
#Set giới hạn laser
	def shoot_laser(self):
		self.lasers.add(Laser(self.rect.center,-8,self.rect.bottom))
#update 
	def update(self):
		self.get_input()  #Xử lý tác vụ di chuyển, bắn
		self.constraint()# Giới hạn di chuyển trong màn hình
		self.recharge() #Điểm tra thời gian hồi chiêu
		self.lasers.update()# (4) Cập nhật vị trí của đạn