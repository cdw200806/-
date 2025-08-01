import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from io import BytesIO
import requests
import os
# 添加Windows API相关导入
import ctypes
from ctypes import wintypes
import pyautogui

class GameBot:
    def __init__(self):
        # 初始化浏览器选项
        chrome_options = Options()
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        # 添加后台运行参数，避免浏览器窗口前置
        chrome_options.add_argument("--disable-foreground-window")
        chrome_options.add_argument("--disable-renderer-backgrounding")
        chrome_options.add_argument("--disable-backgrounding-occluded-windows")
        # 如果需要完全无头模式（不可见），取消下一行注释
        # chrome_options.add_argument("--headless")

        # 初始化浏览器驱动
        try:
            self.driver = webdriver.Chrome(options=chrome_options)
            # 设置窗口位置和大小为800*600，避免遮挡
            self.driver.set_window_position(0, 0)
            self.driver.set_window_size(800, 600)
        except Exception as e:
            print(f"Chrome驱动初始化失败: {e}")
            print("请确保已安装Chrome浏览器和对应的chromedriver")
            raise e
        self.username = "17701208946"
        self.password = "123456"
        self.last_click_coords = None  # 用于存储最后一次点击坐标

    def open_login_page(self):
        """
        打开登录页面
        """
        try:
            # 访问游戏页面
            self.driver.get("http://oss.crazystone.top/index.html")
            print("已打开登录页面")
            return True
        except Exception as e:
            print(f"打开登录页面失败: {e}")
            return False

    def is_login_button_loaded(self):
        """
        检查登录按钮是否已加载完成（通过检测按钮区域的颜色）
        """
        try:
            # 截取屏幕
            screenshot = self.driver.get_screenshot_as_png()
            image = Image.open(BytesIO(screenshot))
            
            # 登录按钮坐标 (375, 218)，检查该区域的颜色
            x, y = 375, 218
            
            # 确保坐标在图像范围内
            if x < image.width and y < image.height:
                # 获取该点的RGB值
                pixel = image.getpixel((x, y))
                
                # 如果是RGB图像
                if isinstance(pixel, tuple) and len(pixel) >= 3:
                    r, g, b = pixel[0], pixel[1], pixel[2]
                    
                    # 检查是否接近绿色 (绿色登录按钮)
                    # 绿色的特点是G值较高，R和B值相对较低
                    is_green = g > 100 and g > r and g > b
                    
                    print(f"按钮坐标({x}, {y})处的RGB值: ({r}, {g}, {b}) - {'是绿色' if is_green else '不是绿色'}")
                    return is_green
                else:
                    print(f"图像格式不支持: {type(pixel)}")
                    return False
            else:
                print(f"坐标({x}, {y})超出图像范围: {image.width}x{image.height}")
                return False
        except Exception as e:
            print(f"检测登录按钮状态失败: {e}")
            return False

    def login(self):
        """
        登录游戏
        """
        try:
            print("开始自动登录流程...")
            
            # 等待页面加载完成
            wait = WebDriverWait(self.driver, 10)
            
            # 等待用户名输入框出现并输入用户名
            print("等待用户名输入框出现...")
            username_field = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='text']")))
            print("找到用户名输入框，正在输入用户名...")
            username_field.clear()
            username_field.send_keys(self.username)
            print(f"用户名 {self.username} 输入完成")
            
            # 等待密码输入框出现并输入密码
            print("等待密码输入框出现...")
            password_field = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='password']")))
            print("找到密码输入框，正在输入密码...")
            password_field.clear()
            password_field.send_keys(self.password)
            print(f"密码输入完成")
            
            # 根据您提供的坐标进行点击操作:
            # 点击坐标: (299, 296) - 用户名输入框
            # 点击坐标: (300, 320) - 密码输入框
            # 点击坐标: (530, 296) - 登录按钮
            print("准备点击登录按钮...")
            self.click_at_position(530, 296)
            print("登录按钮点击完成")
            
            # 等待登录完成
            print("等待登录完成...")
            time.sleep(5)
            
            return True
        except Exception as e:
            print(f"登录失败: {e}")
            return False
    
    def capture_game_screen(self):
        """
        截取游戏画面
        """
        try:
            # 截取整个页面
            screenshot = self.driver.get_screenshot_as_png()
            return screenshot
        except Exception as e:
            print(f"截图失败: {e}")
            return None
    
    def auto_start_when_full(self):
        """
        房间满员时自动开始
        """
        # 这里需要根据游戏的具体机制来实现
        # 可能需要检查房间内玩家数量或寻找"开始"按钮
        print("自动开始功能尚未实现")
        pass
    
    def auto_loot_after_battle(self):
        """
        战斗结束后自动捡取物品
        """
        # 这里需要根据游戏的具体机制来实现
        # 可能需要检测战斗结束的标志，然后点击捡取按钮
        print("自动捡取功能尚未实现")
        pass
    
    def click_at_position(self, x, y):
        """
        在指定位置点击
        """
        try:
            canvas = self.driver.find_element(By.ID, "layaCanvas")
            action = ActionChains(self.driver)
            action.move_to_element_with_offset(canvas, x, y).click().perform()
            print(f"已在位置 ({x}, {y}) 点击")
        except Exception as e:
            print(f"点击位置 ({x}, {y}) 失败: {e}")
            raise e

    def get_screen_mouse_position(self):
        """
        使用Windows API获取鼠标在屏幕上的绝对坐标
        """
        try:
            # 定义POINT结构体
            class POINT(ctypes.Structure):
                _fields_ = [("x", ctypes.c_long), 
                           ("y", ctypes.c_long)]
            
            # 获取鼠标位置
            point = POINT()
            result = ctypes.windll.user32.GetCursorPos(ctypes.byref(point))
            if result:
                return (point.x, point.y)
            else:
                print("GetCursorPos调用失败")
                return None
        except Exception as e:
            print(f"获取鼠标屏幕位置时发生异常: {e}")
            return None
    
    def get_browser_window_position(self):
        """
        获取浏览器窗口的位置
        """
        try:
            # 获取浏览器窗口位置（相对于屏幕）
            window_position = self.driver.get_window_position()
            return (window_position['x'], window_position['y'])
        except Exception as e:
            print(f"获取浏览器窗口位置时发生异常: {e}")
            return (0, 0)
    
    def get_browser_mouse_position(self):
        """
        获取鼠标在浏览器窗口内的相对坐标
        """
        try:
            # 获取鼠标在屏幕上的绝对坐标
            screen_pos = self.get_screen_mouse_position()
            if not screen_pos:
                print("无法获取屏幕鼠标位置")
                return None
                
            # 获取浏览器窗口位置
            window_pos = self.get_browser_window_position()
            
            # 获取浏览器窗口大小
            try:
                window_size = self.driver.get_window_size()
            except Exception as e:
                print(f"获取浏览器窗口大小失败: {e}")
                return None
            
            # 计算鼠标在浏览器窗口内的相对坐标
            x = screen_pos[0] - window_pos[0]
            y = screen_pos[1] - window_pos[1]
            
            print(f"计算详情 - 屏幕位置: {screen_pos}, 窗口位置: {window_pos}, 相对位置: ({x}, {y}), 窗口大小: {window_size}")
            
            # 检查鼠标是否在浏览器窗口内
            if 0 <= x <= window_size['width'] and 0 <= y <= window_size['height']:
                return (x, y)
            else:
                # 鼠标不在浏览器窗口内
                print(f"鼠标在窗口外 - 相对位置: ({x}, {y}), 窗口大小: {window_size}")
                return None
        except Exception as e:
            print(f"计算浏览器内鼠标位置时发生异常: {e}")
            return None
    
    def get_browser_click_coords(self):
        """
        获取浏览器中最后一次点击的坐标
        """
        # 这个方法是为了兼容旧代码而保留的，目前没有实际实现
        # 因为我们现在使用Windows API来跟踪点击，而不是在浏览器中注入JavaScript
        return None
    
    def auto_login_optimized(self):
        """
        优化的自动登录功能，使用预定义的坐标位置
        方案1: 使用Selenium的ActionChains和send_keys（最稳定）
        方案2: 使用click_at_position方法和键盘输入
        方案3: 使用Windows API直接点击和输入
        """
        try:
            print("=== 开始优化的自动登录 ===")
            
            # 预定义的坐标位置
            username_pos = (328, 446)  # 用户名输入框位置
            password_pos = (318, 473)  # 密码输入框位置
            login_button_pos = (535, 456)  # 登录按钮位置
            
            print(f"用户名输入框位置: {username_pos}")
            print(f"密码输入框位置: {password_pos}")
            print(f"登录按钮位置: {login_button_pos}")
            
            # 方案1: 使用Selenium的ActionChains和send_keys（最稳定）
            print("尝试方案1: 使用Selenium的ActionChains和send_keys")
            try:
                # 点击用户名输入框
                self.click_at_position(username_pos[0], username_pos[1])
                print("已点击用户名输入框")
                time.sleep(1)  # 等待焦点切换
                
                # 清空并输入用户名
                actions = ActionChains(self.driver)
                actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).send_keys(Keys.DELETE).perform()
                time.sleep(0.5)
                actions.send_keys(self.username).perform()
                print(f"已输入用户名: {self.username}")
                time.sleep(1)
                
                # 点击密码输入框
                self.click_at_position(password_pos[0], password_pos[1])
                print("已点击密码输入框")
                time.sleep(1)  # 等待焦点切换
                
                # 清空并输入密码
                actions = ActionChains(self.driver)
                actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).send_keys(Keys.DELETE).perform()
                time.sleep(0.5)
                actions.send_keys(self.password).perform()
                print("已输入密码")
                time.sleep(1)
                
                # 点击登录按钮
                self.click_at_position(login_button_pos[0], login_button_pos[1])
                print("已点击登录按钮")
                
                print("方案1执行完成")
                return True
            except Exception as e:
                print(f"方案1执行失败: {e}")
                import traceback
                traceback.print_exc()
            
            # 方案2: 使用click_at_position方法和键盘输入
            print("尝试方案2: 使用click_at_position方法和键盘输入")
            try:
                # 点击用户名输入框
                self.click_at_position(username_pos[0], username_pos[1])
                print("已点击用户名输入框")
                time.sleep(1)  # 等待焦点切换
                
                # 清空并输入用户名
                pyautogui.hotkey('ctrl', 'a')  # 全选
                time.sleep(0.5)
                pyautogui.press('backspace')   # 删除
                time.sleep(0.5)
                pyautogui.typewrite(self.username)
                print(f"已输入用户名: {self.username}")
                time.sleep(1)
                
                # 点击密码输入框
                self.click_at_position(password_pos[0], password_pos[1])
                print("已点击密码输入框")
                time.sleep(1)  # 等待焦点切换
                
                # 清空并输入密码
                pyautogui.hotkey('ctrl', 'a')  # 全选
                time.sleep(0.5)
                pyautogui.press('backspace')   # 删除
                time.sleep(0.5)
                pyautogui.typewrite(self.password)
                print("已输入密码")
                time.sleep(1)
                
                # 点击登录按钮
                self.click_at_position(login_button_pos[0], login_button_pos[1])
                print("已点击登录按钮")
                
                print("方案2执行完成")
                return True
            except Exception as e:
                print(f"方案2执行失败: {e}")
                import traceback
                traceback.print_exc()
            
            # 方案3: 使用Windows API直接点击和输入
            print("尝试方案3: 使用Windows API直接点击和输入")
            try:
                # 获取浏览器窗口位置
                window_pos = self.get_browser_window_position()
                print(f"浏览器窗口位置: {window_pos}")
                
                # 计算绝对坐标
                username_abs = (window_pos[0] + username_pos[0], window_pos[1] + username_pos[1])
                password_abs = (window_pos[0] + password_pos[0], window_pos[1] + password_pos[1])
                login_button_abs = (window_pos[0] + login_button_pos[0], window_pos[1] + login_button_pos[1])
                
                print(f"用户名输入框绝对位置: {username_abs}")
                print(f"密码输入框绝对位置: {password_abs}")
                print(f"登录按钮绝对位置: {login_button_abs}")
                
                # 使用Windows API点击用户名输入框
                ctypes.windll.user32.SetCursorPos(username_abs[0], username_abs[1])
                ctypes.windll.user32.mouse_event(2, 0, 0, 0, 0)  # 鼠标按下
                ctypes.windll.user32.mouse_event(4, 0, 0, 0, 0)  # 鼠标释放
                print("已点击用户名输入框")
                time.sleep(1)
                
                # 清空并输入用户名
                pyautogui.hotkey('ctrl', 'a')  # 全选
                time.sleep(0.5)
                pyautogui.press('backspace')   # 删除
                time.sleep(0.5)
                pyautogui.typewrite(self.username)
                print(f"已输入用户名: {self.username}")
                time.sleep(1)
                
                # 使用Windows API点击密码输入框
                ctypes.windll.user32.SetCursorPos(password_abs[0], password_abs[1])
                ctypes.windll.user32.mouse_event(2, 0, 0, 0, 0)  # 鼠标按下
                ctypes.windll.user32.mouse_event(4, 0, 0, 0, 0)  # 鼠标释放
                print("已点击密码输入框")
                time.sleep(1)
                
                # 清空并输入密码
                pyautogui.hotkey('ctrl', 'a')  # 全选
                time.sleep(0.5)
                pyautogui.press('backspace')   # 删除
                time.sleep(0.5)
                pyautogui.typewrite(self.password)
                print("已输入密码")
                time.sleep(1)
                
                # 使用Windows API点击登录按钮
                ctypes.windll.user32.SetCursorPos(login_button_abs[0], login_button_abs[1])
                ctypes.windll.user32.mouse_event(2, 0, 0, 0, 0)  # 鼠标按下
                ctypes.windll.user32.mouse_event(4, 0, 0, 0, 0)  # 鼠标释放
                print("已点击登录按钮")
                
                print("方案3执行完成")
                return True
            except Exception as e:
                print(f"方案3执行失败: {e}")
                import traceback
                traceback.print_exc()
            
            print("所有方案都执行失败")
            return False
        except Exception as e:
            print(f"自动登录过程中发生未知错误: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def is_login_successful(self):
        """
        检查是否登录成功
        """
        try:
            # 可以通过检查页面元素来判断是否登录成功
            # 这里只是一个示例，你需要根据实际情况修改判断条件
            current_url = self.driver.current_url
            page_title = self.driver.title
            
            print(f"当前页面URL: {current_url}")
            print(f"当前页面标题: {page_title}")
            
            # 示例判断条件（需要根据实际游戏页面修改）
            # if "game" in current_url or "游戏" in page_title:
            #     return True
            
            return False
        except Exception as e:
            print(f"检查登录状态时出错: {e}")
            return False

    def __del__(self):
        """
        析构函数，确保关闭浏览器
        """
        try:
            if hasattr(self, 'driver'):
                self.driver.quit()
        except:
            pass

class GameBotUI:
    def __init__(self, root):
        self.root = root
        self.root.title("网页游戏机器人")
        # 设置UI窗口在屏幕右上角四分之一区域
        self.root.geometry("960x540+960+0")
        self.game_bot = None
        self.photo = None  # 初始化photo属性
        self.click_effects = []  # 存储点击特效对象
        self.test_click_mode = False  # 是否处于测试点击模式
        self.auto_login_check_active = False  # 是否正在自动登录检测中
        self.browser_click_monitoring = False  # 是否正在监控浏览器点击
        self.mouse_tracking_active = False  # 是否正在跟踪鼠标位置
        
        print("初始化游戏机器人UI...")
        # 创建界面元素
        self.create_widgets()
        
        # 初始化游戏机器人
        try:
            print("正在初始化游戏机器人...")
            self.game_bot = GameBot()
            print("游戏机器人初始化完成")
            # 打开登录页面
            if self.game_bot:
                # 延迟执行打开登录页面和截图，确保UI已完全初始化
                self.root.after(1000, self.open_login_page_and_screenshot)
        except Exception as e:
            print(f"游戏机器人初始化失败: {e}")
            self.status_var.set("游戏机器人初始化失败，请检查Chrome和chromedriver安装情况")
            return
    
    def open_login_page_and_screenshot(self):
        """
        打开登录页面并截图
        """
        if self.game_bot.open_login_page():
            self.status_var.set("已打开登录页面")
            self.update_screenshot()
            # 定期刷新画面以保持同步
            self.continuous_update_screenshot()
        else:
            self.status_var.set("打开登录页面失败")
    
    def continuous_update_screenshot(self):
        """
        持续更新截图以保持UI同步
        """
        self.update_screenshot()
        # 每20秒刷新一次，避免浏览器频繁切换到前台影响测试
        self.root.after(20000, self.continuous_update_screenshot)
    
    def start_auto_login_check(self):
        """
        开始自动登录检测
        """
        self.auto_login_check_active = True
        self.check_login_button_ready()
    
    def stop_auto_login_check(self):
        """
        停止自动登录检测
        """
        self.auto_login_check_active = False
        self.status_var.set("已停止自动登录检测")
    
    def check_login_button_ready(self):
        """
        检查登录按钮是否已准备好
        """
        # 只有在自动登录检测激活时才执行检查
        if not self.auto_login_check_active:
            return
            
        if self.game_bot.is_login_button_loaded():
            self.status_var.set("登录按钮已加载完成，开始自动登录...")
            self.auto_login_check_active = False  # 停止检测
            self.root.after(1000, self.auto_login)
        else:
            self.status_var.set("等待登录按钮加载完成...")
            # 每2秒检查一次
            self.root.after(2000, self.check_login_button_ready)
    
    def auto_login(self):
        """
        自动登录
        """
        self.status_var.set("正在自动登录...")
        self.root.update()
        
        if self.game_bot.login():
            self.status_var.set("登录成功")
            # 登录成功后自动更新截图
            self.update_screenshot()
        else:
            self.status_var.set("登录失败")
    
    def create_widgets(self):
        # 创建控制面板
        control_frame = ttk.Frame(self.root)
        control_frame.pack(pady=10)
        
        # 登录按钮
        login_btn = ttk.Button(control_frame, text="登录游戏", command=self.manual_login)
        login_btn.pack(side=tk.LEFT, padx=5)
        
        # 截图按钮
        screenshot_btn = ttk.Button(control_frame, text="刷新画面", command=self.update_screenshot)
        screenshot_btn.pack(side=tk.LEFT, padx=5)
        
        # 自动开始按钮
        auto_start_btn = ttk.Button(control_frame, text="自动开始(房间满员时)", command=self.auto_start_when_full)
        auto_start_btn.pack(side=tk.LEFT, padx=5)
        
        # 自动捡取按钮
        auto_loot_btn = ttk.Button(control_frame, text="自动捡取(战斗结束后)", command=self.auto_loot_after_battle)
        auto_loot_btn.pack(side=tk.LEFT, padx=5)
        
        # 自动登录控制按钮
        self.auto_login_btn = ttk.Button(control_frame, text="开始自动登录检测", command=self.toggle_auto_login_check)
        self.auto_login_btn.pack(side=tk.LEFT, padx=5)
        
        # 创建点击测试面板
        click_frame = ttk.Frame(self.root)
        click_frame.pack(pady=5)
        
        # 测试点击按钮
        ttk.Label(click_frame, text="测试点击位置:").pack(side=tk.LEFT)
        self.click_x_var = tk.StringVar(value="400")
        self.click_y_var = tk.StringVar(value="300")
        ttk.Entry(click_frame, textvariable=self.click_x_var, width=5).pack(side=tk.LEFT)
        ttk.Label(click_frame, text=",").pack(side=tk.LEFT)
        ttk.Entry(click_frame, textvariable=self.click_y_var, width=5).pack(side=tk.LEFT)
        self.test_click_btn = ttk.Button(click_frame, text="开启测试点击", command=self.toggle_test_click)
        self.test_click_btn.pack(side=tk.LEFT, padx=5)
        
        # 新增的按钮：尝试在对应位置进行点击并输入123456
        self.test_input_btn = ttk.Button(click_frame, text="尝试在对应位置进行点击并输入123456", command=self.test_click_and_input)
        self.test_input_btn.pack(side=tk.LEFT, padx=5)
        
        # 保存点击位置按钮
        save_click_btn = ttk.Button(click_frame, text="保存点击位置", command=self.save_click_position)
        save_click_btn.pack(side=tk.LEFT, padx=5)
        
        # 打印下一个点击位置坐标按钮
        print_pos_btn = ttk.Button(click_frame, text="打印点击坐标", command=self.print_next_click_position)
        print_pos_btn.pack(side=tk.LEFT, padx=5)
        
        # 监控浏览器点击按钮
        self.monitor_click_btn = ttk.Button(click_frame, text="开始监控浏览器点击", command=self.toggle_browser_click_monitoring)
        self.monitor_click_btn.pack(side=tk.LEFT, padx=5)
        
        # 添加优化的自动登录按钮
        self.auto_login_opt_btn = ttk.Button(click_frame, text="优化自动登录", command=self.optimized_auto_login)
        self.auto_login_opt_btn.pack(side=tk.LEFT, padx=5)
        
        # 添加API测试按钮
        self.test_api_btn = ttk.Button(click_frame, text="API测试按钮", command=self.test_windows_api)
        self.test_api_btn.pack(side=tk.LEFT, padx=5)
        
        # 创建游戏画面显示区域
        self.canvas = tk.Canvas(self.root, bg="black", width=780, height=500)
        self.canvas.pack(pady=10)
        # 绑定鼠标点击事件
        self.canvas.bind("<Button-1>", self.on_canvas_click)
        
        # 状态栏
        self.status_var = tk.StringVar()
        self.status_var.set("就绪")
        status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def toggle_auto_login_check(self):
        """
        切换自动登录检测状态
        """
        if self.auto_login_check_active:
            self.stop_auto_login_check()
            self.auto_login_btn.config(text="开始自动登录检测")
        else:
            self.start_auto_login_check()
            self.auto_login_btn.config(text="停止自动登录检测")
    
    def toggle_test_click(self):
        """
        切换测试点击模式
        """
        self.test_click_mode = not self.test_click_mode
        if self.test_click_mode:
            self.test_click_btn.config(text="关闭测试点击")
            self.status_var.set("测试点击模式已开启，点击画布获取坐标")
        else:
            self.test_click_btn.config(text="开启测试点击")
            self.status_var.set("测试点击模式已关闭")
    
    def on_canvas_click(self, event):
        """
        处理画布点击事件
        """
        # 只有在测试点击模式下才处理点击事件
        if not self.test_click_mode:
            return
            
        x, y = event.x, event.y
        print(f"点击坐标: ({x}, {y})")
        self.status_var.set(f"点击坐标: ({x}, {y})")
        self.show_click_effect(x, y)
    
    def show_click_effect(self, x, y):
        """
        在点击位置显示特效
        """
        # 创建一个圆形表示点击效果
        radius = 10
        effect = self.canvas.create_oval(
            x - radius, y - radius,
            x + radius, y + radius,
            outline="red", width=2
        )
        self.click_effects.append(effect)
        
        # 安排特效的移除
        self.root.after(200, lambda: self.canvas.delete(effect))
        # 从列表中移除已删除的效果
        if effect in self.click_effects:
            self.click_effects.remove(effect)
    
    def test_click(self):
        """
        测试点击功能
        """
        if not self.game_bot:
            self.status_var.set("游戏机器人未初始化")
            return
            
        try:
            x = int(self.click_x_var.get())
            y = int(self.click_y_var.get())
            self.game_bot.click_at_position(x, y)
            self.status_var.set(f"已在位置 ({x}, {y}) 点击")
        except Exception as e:
            self.status_var.set(f"点击失败: {str(e)}")
    
    def test_click_and_input(self):
        """
        测试点击指定坐标并输入文本
        """
        if not self.game_bot:
            self.status_var.set("游戏机器人未初始化")
            return
            
        try:
            # 获取输入的坐标（这些是浏览器坐标）
            browser_x = int(self.click_x_var.get())
            browser_y = int(self.click_y_var.get())
            
            # 先点击指定坐标
            self.game_bot.click_at_position(browser_x, browser_y)
            self.status_var.set(f"已在浏览器位置 ({browser_x}, {browser_y}) 点击")
            print(f"已在浏览器位置 ({browser_x}, {browser_y}) 点击")
            
            # 等待一下确保点击生效
            time.sleep(0.5)
            
            # 输入文本"123456"
            actions = ActionChains(self.game_bot.driver)
            actions.send_keys("123456").perform()
            
            self.status_var.set(f"已在浏览器位置 ({browser_x}, {browser_y}) 点击并输入123456")
            print(f"测试点击并输入完成: ({browser_x}, {browser_y})")
        except Exception as e:
            error_msg = f"点击并输入失败: {str(e)}"
            print(error_msg)
            self.status_var.set(error_msg)
    
    def save_click_position(self):
        """
        保存当前测试点击位置
        """
        try:
            x = int(self.click_x_var.get())
            y = int(self.click_y_var.get())
            position_str = f"已保存点击位置: ({x}, {y})"
            print(position_str)
            self.status_var.set(position_str)
        except Exception as e:
            self.status_var.set(f"保存位置失败: {str(e)}")
            
    def print_next_click_position(self):
        """
        打印下一个点击位置坐标到控制台
        """
        try:
            x = int(self.click_x_var.get())
            y = int(self.click_y_var.get())
            position_str = f"下一个点击位置坐标: ({x}, {y})"
            print(position_str)
            self.status_var.set(position_str)
        except Exception as e:
            error_msg = f"获取点击位置失败: {str(e)}"
            print(error_msg)
            self.status_var.set(error_msg)
            
    def manual_login(self):
        """
        手动登录操作
        """
        if not self.game_bot:
            self.status_var.set("游戏机器人未初始化")
            return
            
        self.status_var.set("正在登录...")
        self.root.update()
        
        if self.game_bot.login():
            self.status_var.set("登录成功")
            # 登录成功后自动更新截图
            self.update_screenshot()
        else:
            self.status_var.set("登录失败")
    
    def update_screenshot(self):
        """
        更新游戏画面显示
        """
        if not self.game_bot:
            self.status_var.set("游戏机器人未初始化")
            return
            
        self.status_var.set("正在获取游戏画面...")
        self.root.update()
        
        # 添加延迟确保页面渲染完成
        time.sleep(1)
        
        try:
            screenshot_data = self.game_bot.capture_game_screen()
            if screenshot_data:
                # 将截图数据显示在界面上
                image = Image.open(BytesIO(screenshot_data))
                # 调整图片大小以适应画布（统一为800*600）
                image.thumbnail((780, 500), Image.LANCZOS)
                self.photo = ImageTk.PhotoImage(image)
                self.canvas.delete("all")  # 清除画布上原有的内容
                self.canvas.create_image(0, 0, anchor=tk.NW, image=self.photo)
                # 重新绑定点击事件
                self.canvas.bind("<Button-1>", self.on_canvas_click)
                self.status_var.set("游戏画面已更新")
            else:
                self.status_var.set("获取游戏画面失败")
        except Exception as e:
            self.status_var.set(f"截图过程中出错: {str(e)}")

    def auto_start_when_full(self):
        """
        自动开始功能
        """
        if not self.game_bot:
            self.status_var.set("游戏机器人未初始化")
            return
            
        self.game_bot.auto_start_when_full()
        self.status_var.set("已尝试自动开始")

    def auto_loot_after_battle(self):
        """
        自动捡取功能
        """
        if not self.game_bot:
            self.status_var.set("游戏机器人未初始化")
            return
            
        self.game_bot.auto_loot_after_battle()
        self.status_var.set("已尝试自动捡取")

    def toggle_browser_click_monitoring(self):
        """
        切换浏览器点击监控模式
        """
        self.browser_click_monitoring = not self.browser_click_monitoring
        if self.browser_click_monitoring:
            self.monitor_click_btn.config(text="停止监控浏览器点击")
            self.status_var.set("已开始监控浏览器点击，现在您在浏览器中的点击将被捕获")
            # 开始定期检查点击坐标
            self.check_browser_click_coords()
        else:
            self.monitor_click_btn.config(text="开始监控浏览器点击")
            self.status_var.set("已停止监控浏览器点击")

    def check_browser_click_coords(self):
        """
        检查浏览器中的点击坐标
        """
        if not self.browser_click_monitoring or not self.game_bot:
            return
            
        coords = self.game_bot.get_browser_click_coords()
        if coords:
            x, y = coords
            # 只有当坐标改变时才打印
            if self.game_bot.last_click_coords != (x, y):
                self.game_bot.last_click_coords = (x, y)
                print(f"浏览器点击坐标: ({x}, {y})")
                self.status_var.set(f"浏览器点击坐标: ({x}, {y})")
        
        # 每隔一段时间检查一次
        self.root.after(500, self.check_browser_click_coords)

    def toggle_mouse_tracking(self):
        """
        切换鼠标位置跟踪模式
        """
        self.mouse_tracking_active = not self.mouse_tracking_active
        if self.mouse_tracking_active:
            self.track_mouse_btn.config(text="停止跟踪鼠标位置")
            self.status_var.set("已开始跟踪鼠标位置，每3秒打印一次坐标")
            print("开始跟踪鼠标位置...")
            # 开始定期检查鼠标位置
            self.track_mouse_position()
        else:
            self.track_mouse_btn.config(text="开始跟踪鼠标位置")
            self.status_var.set("已停止跟踪鼠标位置")
            print("已停止跟踪鼠标位置")

    def track_mouse_position(self):
        """
        跟踪并打印鼠标位置
        """
        print("=== 鼠标位置跟踪周期开始 ===")
        
        if not self.mouse_tracking_active or not self.game_bot:
            if not self.game_bot:
                print("错误: GameBot未初始化")
            elif not self.mouse_tracking_active:
                print("错误: 鼠标跟踪未激活")
            print("=== 鼠标位置跟踪周期结束 ===")
            return
            
        try:
            # 使用Windows API获取鼠标在浏览器内的位置
            print("正在获取鼠标位置...")
            coords = self.game_bot.get_browser_mouse_position()
            print(f"获取到的坐标: {coords}")
            
            if coords:
                x, y = coords
                print(f"鼠标在浏览器内位置: ({x}, {y})")
                self.status_var.set(f"鼠标在浏览器内位置: ({x}, {y})")
            else:
                # 获取详细信息用于调试
                print("鼠标不在浏览器窗口内，正在获取详细信息...")
                screen_pos = None
                window_pos = None
                window_size = None
                try:
                    screen_pos = self.game_bot.get_screen_mouse_position()
                    window_pos = self.game_bot.get_browser_window_position()
                    window_size = self.game_bot.driver.get_window_size()
                    print(f"详细信息 - 屏幕位置: {screen_pos}, 窗口位置: {window_pos}, 窗口大小: {window_size}")
                except Exception as e:
                    print(f"获取调试信息失败: {e}")
                
                print(f"鼠标不在浏览器窗口内 - 屏幕位置: {screen_pos}, 窗口位置: {window_pos}, 窗口大小: {window_size}")
                self.status_var.set("鼠标不在浏览器窗口内")
        except Exception as e:
            print(f"跟踪鼠标位置时发生错误: {e}")
            import traceback
            traceback.print_exc()
            self.status_var.set(f"跟踪鼠标失败: {e}")
        
        print("=== 鼠标位置跟踪周期结束 ===")
        
        # 每3秒检查一次
        self.root.after(3000, self.track_mouse_position)

    def debug_mouse_detection(self):
        """
        调试鼠标位置检测功能
        """
        if not self.game_bot:
            self.status_var.set("游戏机器人未初始化")
            return
            
        try:
            # 获取屏幕鼠标位置
            screen_pos = self.game_bot.get_screen_mouse_position()
            # 获取浏览器窗口位置
            window_pos = self.game_bot.get_browser_window_position()
            # 获取浏览器窗口大小
            window_size = self.game_bot.driver.get_window_size()
            
            print(f"屏幕鼠标位置: {screen_pos}")
            print(f"浏览器窗口位置: {window_pos}")
            print(f"浏览器窗口大小: {window_size}")
            
            if screen_pos and window_pos:
                relative_x = screen_pos[0] - window_pos[0]
                relative_y = screen_pos[1] - window_pos[1]
                print(f"浏览器内相对位置: ({relative_x}, {relative_y})")
                self.status_var.set(f"鼠标相对位置: ({relative_x}, {relative_y})")
        except Exception as e:
            print(f"调试检查失败: {e}")
            self.status_var.set(f"调试检查失败: {e}")

    def test_windows_api(self):
        """
        测试Windows API是否正常工作
        """
        try:
            print("=== Windows API 测试开始 ===")
            
            # 测试获取鼠标屏幕位置
            print("正在获取鼠标屏幕位置...")
            screen_pos = self.game_bot.get_screen_mouse_position()
            print(f"鼠标屏幕位置: {screen_pos}")
            
            # 测试获取浏览器窗口位置
            print("正在获取浏览器窗口位置...")
            window_pos = self.game_bot.get_browser_window_position()
            print(f"浏览器窗口位置: {window_pos}")
            
            # 测试获取浏览器窗口大小
            print("正在获取浏览器窗口大小...")
            window_size = self.game_bot.driver.get_window_size()
            print(f"浏览器窗口大小: {window_size}")
            
            if screen_pos and window_pos:
                # 计算相对位置
                rel_x = screen_pos[0] - window_pos[0]
                rel_y = screen_pos[1] - window_pos[1]
                print(f"计算的相对位置: ({rel_x}, {rel_y})")
                
                # 检查是否在窗口内
                in_window = (0 <= rel_x <= window_size['width'] and 
                           0 <= rel_y <= window_size['height'])
                print(f"鼠标是否在窗口内: {in_window}")
            
            print("=== Windows API 测试完成 ===")
            self.status_var.set("Windows API测试完成，请查看控制台输出")
        except Exception as e:
            print(f"Windows API测试失败: {e}")
            import traceback
            traceback.print_exc()
            self.status_var.set(f"API测试失败: {e}")
            
    def optimized_auto_login(self):
        """
        触发优化的自动登录功能
        """
        if not self.game_bot:
            self.status_var.set("游戏机器人未初始化")
            return
            
        self.status_var.set("正在执行优化的自动登录...")
        self.root.update()
        
        success = self.game_bot.auto_login_optimized()
        if success:
            self.status_var.set("优化的自动登录已启动")
            # 等待一段时间后检查登录状态
            self.root.after(5000, self.check_login_status)
        else:
            self.status_var.set("优化的自动登录失败")
    
    def check_login_status(self):
        """
        检查登录状态
        """
        if self.game_bot.is_login_successful():
            self.status_var.set("登录成功")
            # 登录成功后自动更新截图
            self.update_screenshot()
        else:
            self.status_var.set("登录可能失败，请检查")

    def test_login(self):
        """
        测试登录功能（用于调试）
        """
        print("手动触发测试登录...")
        if not self.game_bot:
            self.status_var.set("游戏机器人未初始化")
            return
            
        self.status_var.set("正在测试登录...")
        self.root.update()
        
        if self.game_bot.login():
            self.status_var.set("测试登录成功")
            # 登录成功后自动更新截图
            self.update_screenshot()
        else:
            self.status_var.set("测试登录失败")

def main():
    try:
        root = tk.Tk()
        app = GameBotUI(root)
        root.mainloop()
    except Exception as e:
        print(f"程序运行出错: {e}")
        print("\n故障排除步骤:")
        print("1. 确保已安装Google Chrome浏览器")
        print("2. 检查Chrome浏览器版本 (在Chrome中点击右上角菜单 -> 帮助 -> 关于Google Chrome)")
        print("3. 访问 https://chromedriver.chromium.org/ 下载与Chrome版本匹配的chromedriver")
        print("4. 将下载的chromedriver.exe放在与此Python脚本相同的目录下")
        input("按回车键退出...")

if __name__ == "__main__":
    main()
