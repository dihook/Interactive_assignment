import sys     #导入sys模块,使用sys.exit()函数退出程序 内置模块
import pygame  #导入pygame模块,使用pygame模块中的函数  第三方模块
import time 
 
pygame.init()  #初始化pygame,必须有

bg_color1 = (79,142,247)  #设置背景颜色 RGB颜色模式
bg_color2 = (255,0,0)
bg_color3 = (249,160,63)

"Screen"
screen_image = pygame.display.set_mode((1000,600))  #显示窗口和控制窗口大小
screen_rect = screen_image.get_rect()

"Title"
pygame.display.set_caption("airShip Invasion")  #设置窗口标题

#pygame.display.flip()  #更新屏幕内容
#time.sleep(2) #暂停2秒

#screen_image.fill(bg_color2)  
#pygame.display.flip() 
#time.sleep(2)

"Ship"
ship_image = pygame.image.load("airplane.bmp")  #加载图像
ship_rect = ship_image.get_rect()  #获取图像矩形
#ship_image = pygame.transform.scale(ship_image,(100,100))  #调整图像大小
#pygame.image.save(ship_image, "ship_resize.bmp")  #保存调整后的图像
ship_rect.midbottom = screen_rect.midbottom  #设置图像位置为屏幕中央
moving_left = False
moving_right = False

ship_speed = 1
#clock = pygame.time.Clock()

"bullet"
bullets = []
#bullet_rect = pygame.Rect(0,0,4,15)
#bullet_rect.midbottom = ship_rect.midtop  #设置子弹位置为飞船正上方

#"Text"
#txt_font = pygame.font.SysFont(None, 48)  
#text_image = txt_font.render("Hello, Pygame!", True, bg_color2, bg_color3)  #创建文本图像
#txt_rect = text_image.get_rect()
#txt_rect.x = 500
#txt_rect.y = 20

"Event Loop"
while  True:
	for event in pygame.event.get(): #获取事件
		#print(event)  #打印事件test
		if event.type == pygame.QUIT:  #如果单击关闭窗口,则退出程序
			sys.exit()
		elif event.type == pygame.KEYDOWN:  #如果按下键盘
			if event.key == pygame.K_LEFT:
				moving_left = True
			if event.key == pygame.K_RIGHT:
				moving_right = True
			if event.key == pygame.K_SPACE:
				if len(bullets) < 2:  #限制屏幕上子弹数量
					new_bullet_rect = pygame.Rect(0,0,3,15)
					new_bullet_rect.midbottom = ship_rect.midtop
					bullets.append(new_bullet_rect)
            
		elif event.type == pygame.KEYUP: #松开可以停止
			if event.key == pygame.K_LEFT:
				moving_left = False
			if event.key == pygame.K_RIGHT:
				moving_right = False
                
	if moving_left and ship_rect.left > 0:
		ship_rect.x -= ship_speed
	if moving_right and ship_rect.right < screen_rect.right:
		ship_rect.x += ship_speed


	#bullet_rect.y -= 1
	#if bullet_rect.bottom < 0:
		#bullet_rect.midbottom = ship_rect.midtop
    
	"Draw"
	screen_image.fill(bg_color1)  #设置背景色
	screen_image.blit(ship_image, ship_rect)  #绘制图像
	#pygame.draw.rect(screen_image, bg_color2, bullet_rect)  #绘制
	#screen_image.blit(text_image, txt_rect)  #绘制文本
	for bullet_rect in bullets:
		pygame.draw.rect(screen_image, bg_color2, bullet_rect) 
		bullet_rect.y -= 1
		if bullet_rect.bottom < 0:
			bullets.remove(bullet_rect)
        
	pygame.display.flip()  #更新屏幕内容                
