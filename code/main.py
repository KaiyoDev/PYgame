#import pygame and system
import pygame, sys
import self
from player import Player
#import vật cản và enemy
import obstacle
from alien import Alien, Extra
from random import choice, randint
from laser import Laser
 
class Game:
	def __init__(self):
		# Player setup
		player_sprite = Player((screen_width / 2,screen_height),screen_width,5)
		self.player = pygame.sprite.GroupSingle(player_sprite)

		# health and score setup
		self.lives = 3
		self.live_surf = pygame.image.load('../graphics/player.png').convert_alpha()#convert_alpha tối ưu hiển thị images
		# Vị trí bắt đầu hiển thị các mạng
		self.live_x_start_pos = screen_width - (self.live_surf.get_size()[0] * 2 + 20)
		# Score ban đầu
		self.score = 0
		#import font score
		self.font = pygame.font.Font('../font/Pixeled.ttf',20)

		# Obstacle setup
		self.shape = obstacle.shape
		self.block_size = 6
		self.blocks = pygame.sprite.Group()
		# số lượng obstacle khởi tạo
		self.obstacle_amount = 4
		# Tính toán vị trí x để đặt các chướng ngại vật, Chia màn hình thành 4 phần bằng nhau, moi chướng ngại vật sẽ nằm ở vị trí 0%, 25%, 50%, 75% chiều rộng màn hình
		self.obstacle_x_positions = [num * (screen_width / self.obstacle_amount) for num in range(self.obstacle_amount)]
		# tạo nhiều obstacles ,offset vị trí bắt đầu theo chiều ngang,vị trí y cố định 480 pixel từ đỉnh màn hình
		self.create_multiple_obstacles(*self.obstacle_x_positions, x_start = screen_width / 15, y_start = 480)

		# Alien setup
		self.aliens = pygame.sprite.Group()
		self.alien_lasers = pygame.sprite.Group()
		self.alien_setup(rows = 6, cols = 8)
		self.alien_direction = 1

		# Extra setup
		self.extra = pygame.sprite.GroupSingle()
		self.extra_spawn_time = randint(40,80)

		# Audio
		music = pygame.mixer.Sound('../audio/music.wav')
		music.set_volume(0.2)# mức âm 20%
		music.play(loops = -1) #Phát lặp vô hạn
		self.laser_sound = pygame.mixer.Sound('../audio/laser.wav')
		self.laser_sound.set_volume(0.5)
		self.explosion_sound = pygame.mixer.Sound('../audio/explosion.wav')
		self.explosion_sound.set_volume(0.3)

	 #tạo vị trí ban đầu theo trục x,y,khoảng cách di chuyển theo trục x
	def create_obstacle(self, x_start, y_start,offset_x):
		# ma trận 2D vòng lặp lồng nhau qua từng hàng và từng cột của ma trận
		for row_index, row in enumerate(self.shape):
			for col_index,col in enumerate(row):
				# tạo khối có kí tự x
				if col == 'x':
					x = x_start + col_index * self.block_size + offset_x #Vị trí ban đầu + (số cột * kích thước khối) + offset điều chỉnh
					y = y_start + row_index * self.block_size #Vị trí ban đầu + (số hàng * kích thước khối)
					block = obstacle.Block(self.block_size,(241,79,80),x,y)#kích thước và màu
					self.blocks.add(block)
# tạo nhiều obstacles,các giá trị offset (khoảng cách) theo trục x
	def create_multiple_obstacles(self,*offset,x_start,y_start):
		# Vòng lặp qua từng giá trị offset_x trong danh sách offset
		# Với mỗi offset_x tạo 1 obstacle riêng biệt
		for offset_x in offset:
			self.create_obstacle(x_start,y_start,offset_x)
	# set up alien position
	def alien_setup(self,rows,cols,x_distance = 60,y_distance = 48,x_offset = 70, y_offset = 100):
		for row_index, row in enumerate(range(rows)):
			for col_index, col in enumerate(range(cols)):
				x = col_index * x_distance + x_offset
				y = row_index * y_distance + y_offset
				# Set color alien
				if row_index == 0: alien_sprite = Alien('yellow',x,y)
				elif 1 <= row_index <= 2: alien_sprite = Alien('green',x,y)
				else: alien_sprite = Alien('red',x,y)
				self.aliens.add(alien_sprite)

	# kiểm tra vị trí của các alien
	def alien_position_checker(self):
		all_aliens = self.aliens.sprites()
		for alien in all_aliens:
			if alien.rect.right >= screen_width:
				self.alien_direction = -1
				self.alien_move_down(2)
			elif alien.rect.left <= 0:
				self.alien_direction = 1
				self.alien_move_down(2)

	# di chuyển toàn bộ các alien
	def alien_move_down(self,distance):
		if self.aliens:
			for alien in self.aliens.sprites():
				alien.rect.y += distance

	# set alien acttack
	def alien_shoot(self):
		if self.aliens.sprites():
			# Chọn ngẫu nhiên một alien để bắn đạn laser về phía người chơi
			random_alien = choice(self.aliens.sprites())
			# vị trí đường đạn,tốc độ,Chiều cao màn hình(đạn ra khỏi màn hình)
			laser_sprite = Laser(random_alien.rect.center,6,screen_height)
			# lệnh này update đạn alien
			self.alien_lasers.add(laser_sprite)
			self.laser_sound.play()

	# giảm thời gian spawn
	def extra_alien_timer(self):
		self.extra_spawn_time -= 1
		# Khi bộ đếm đạt 0 hoặc âm → đến thời điểm tạo alien mới
		if self.extra_spawn_time <= 0:
			# Tạo alien đặc biệt
			self.extra.add(Extra(choice(['right','left']),screen_width))
			# Tạo giá trị ngẫu nhiên từ 400 đến 800 để xuất hiện tiếp
			self.extra_spawn_time = randint(400,800)

	def collision_checks(self):
		# player lasers check
		if self.player.sprite.lasers:
			# Lặp lại tất cả các viên đạn mà người chơi đã bắn
			for laser in self.player.sprite.lasers:
				# đạn gặp block sẽ mất self.block = obstacles
				if pygame.sprite.spritecollide(laser,self.blocks,True):
					laser.kill()
					

				# Hàm kiểm tra va chạm giữa 1 sprite (đạn) và 1 nhóm sprite (các alien)
				aliens_hit = pygame.sprite.spritecollide(laser,self.aliens,True)
				if aliens_hit:
					for alien in aliens_hit:
						self.score += alien.value
					# Xóa viên đạn khỏi game khi đã trúng mục tiêu
					laser.kill()
					self.explosion_sound.play()

				# Hàm kiểm tra va chạm giữa 1 sprite (đạn) và extra alien
				if pygame.sprite.spritecollide(laser,self.extra,True):
					self.score += 500
					laser.kill()

		# alien lasers 
		if self.alien_lasers:
			for laser in self.alien_lasers:
				# kiểm tra va chạm giữa 1 sprite (đạn) và 1 nhóm sprite (các block)
				if pygame.sprite.spritecollide(laser,self.blocks,True):
					# Xóa viên đạn khỏi game khi nó chạm vào block
					laser.kill()
				# kiểm tra va chạm giữa 1 sprite (đạn laser) và 1 nhóm sprite (người chơi)
				if pygame.sprite.spritecollide(laser,self.player,False):
					laser.kill()
					self.lives -= 1
					if self.lives <= 0:
						pygame.quit()
						sys.exit()

		# aliens
		if self.aliens:
			for alien in self.aliens:
				# Va chạm giữa alien và chướng ngại vật
				pygame.sprite.spritecollide(alien,self.blocks,True)
				# Va chạm giữa alien và người chơi
				if pygame.sprite.spritecollide(alien,self.player,False):
					pygame.quit()
					sys.exit()

	# Tạo vòng lặp để hiển thị các mạng dự trữ
	def display_lives(self):
		for live in range(self.lives - 1):
			# Vị trí bắt đầu live (từ bên trái),Lấy chiều rộng của hình ảnh mạng sống,Khoảng cách giữa các icon mạng sống
			x = self.live_x_start_pos + (live * (self.live_surf.get_size()[0] + 10))
			# Hiển thị lên màn hình
			screen.blit(self.live_surf,(x,8))

	# Tạo surface để hiển thị điểm
	def display_score(self):
		score_surf = self.font.render(f'score: {self.score}',False,'white')
		score_rect = score_surf.get_rect(topleft = (10,-10))
		screen.blit(score_surf,score_rect)

	def victory_message(self):
		if not self.aliens.sprites():
			victory_surf = self.font.render('You won',False,'white')
			victory_rect = victory_surf.get_rect(center = (screen_width / 2, screen_height / 2))
			screen.blit(victory_surf,victory_rect)

	# Cập nhật trạng thái các đối tượng
	def run(self):
		self.player.update()
		self.alien_lasers.update()
		self.extra.update()
		
		self.aliens.update(self.alien_direction)
		self.alien_position_checker()
		self.extra_alien_timer()
		self.collision_checks()
		
		self.player.sprite.lasers.draw(screen)
		self.player.draw(screen)
		self.blocks.draw(screen)
		self.aliens.draw(screen)
		self.alien_lasers.draw(screen)
		self.extra.draw(screen)
		self.display_lives()
		self.display_score()
		self.victory_message()
#CRT dùng để tạo hiệu ứng màn hình TV cổ điển
class CRT:
	def __init__(self):
		self.tv = pygame.image.load('../graphics/tv.png').convert_alpha()
		self.tv = pygame.transform.scale(self.tv,(screen_width,screen_height))

	def create_crt_lines(self):
		line_height = 3# Độ cao của mỗi đường kẻ (scanline)# Số lượng đường kẻ cần vẽ
		line_amount = int(screen_height / line_height)
		for line in range(line_amount):
			y_pos = line * line_height# Vị trí y của đường kẻ hiện tại
			# Surface để vẽ lên (ảnh TV đã tải)|||||||Màu của đường kẻ (đen)|||||||||||Điểm bắt đầu (x=0, y=y_pos)||||||||Điểm kết thúc (x=screen_width, y=y_pos)||||||||Độ dày của đường kẻ (1 pixel)
			pygame.draw.line(self.tv,'black',(0,y_pos),(screen_width,y_pos),1)

	def draw(self):
		self.tv.set_alpha(randint(75,90))
		self.create_crt_lines()
		screen.blit(self.tv,(0,0))

if __name__ == '__main__':
	pygame.init()# Khởi tạo Pygame
	screen_width = 600# Chiều rộng màn hình
	screen_height = 600# Chiều cao màn hình
	screen = pygame.display.set_mode((screen_width,screen_height))# Tạo cửa sổ game
	clock = pygame.time.Clock()# Tạo đồng hồ để kiểm soát FPS
	game = Game()
	crt = CRT()

	ALIENLASER = pygame.USEREVENT + 1# Tạo ID sự kiện tùy chỉnh
	pygame.time.set_timer(ALIENLASER,800)# Bắn laser mỗi 0.8 giây, càng giảm càng khó

	while True:# Vòng lặp game vô hạn
		for event in pygame.event.get():
			if event.type == pygame.QUIT:# Khi nhấn nút đóng cửa sổ
				pygame.quit()# Tắt Pygame
				sys.exit()# Thoát chương trình
			if event.type == ALIENLASER: # Sự kiện bắn laser của alien
				game.alien_shoot()# Gọi phương thức bắn laser

		screen.fill((30,30,30))# Xóa màn hình với màu xám đen
		game.run()# Chạy logic và vẽ game

		pygame.display.flip()# Cập nhật màn hình
		clock.tick(60)# Giới hạn 60 FPS