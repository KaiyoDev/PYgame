import pygame 
#khởi tạo laser
class Laser(pygame.sprite.Sprite):
	def __init__(self,pos,speed,screen_height):
		super().__init__()
		#tạo môi trường laser
		self.image = pygame.Surface((4,20))
		#màu sắc
		self.image.fill('white')
		#vị trí của laser
		self.rect = self.image.get_rect(center = pos)
		self.speed = speed
		#Giới hạn màn hình
		self.height_y_constraint = screen_height
#Display Destroy
	def destroy(self):
		if self.rect.y <= -50 or self.rect.y >= self.height_y_constraint + 50:   #50 và -50 rect Tự hủy laser khi ra khỏi màn hình
			self.kill()
#Cập nhật laser theo tốc độ
	def update(self):
		self.rect.y += self.speed
		self.destroy()
