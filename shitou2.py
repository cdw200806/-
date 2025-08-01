import time
import ctypes
from ctypes import wintypes
from PIL import ImageGrab
import threading
import keyboard

class ColorDetector:
    def __init__(self):
        self.monitoring = False
        self.running = True
        self.check_position = (1021, 775)  # 需要检测的颜色位置
        self.click_position = (955, 949)   # 满足条件时点击的位置
        self.check_interval = 2.5  # 检测间隔（秒）
        self.paused = True  # 初始状态为暂停
        
    def is_red_color(self, pixel):
        """
        检查像素是否为红色
        红色的特点是R值远大于G和B值
        """
        r, g, b = pixel[0], pixel[1], pixel[2]
        # 判断是否为红色：R值大于150，且R值远大于G和B值
        is_red = r > 150 and r > g * 1.5 and r > b * 1.5
        return is_red
    
    def get_pixel_color(self, x, y):
        """
        获取屏幕上指定位置的颜色
        """
        try:
            # 截取屏幕上的一个像素点
            screenshot = ImageGrab.grab(bbox=(x, y, x+1, y+1))
            pixel = screenshot.getpixel((0, 0))
            return pixel
        except Exception as e:
            print(f"获取像素颜色失败: {e}")
            return None
    
    def get_mouse_position(self):
        """
        获取当前鼠标位置
        """
        try:
            class POINT(ctypes.Structure):
                _fields_ = [("x", ctypes.c_long), 
                           ("y", ctypes.c_long)]
            
            point = POINT()
            ctypes.windll.user32.GetCursorPos(ctypes.byref(point))
            return (point.x, point.y)
        except Exception as e:
            print(f"获取鼠标位置失败: {e}")
            return None
    
    def click_at_position(self, x, y):
        """
        在指定位置点击（使用Windows API）
        """
        try:
            # 移动鼠标到指定位置并点击
            ctypes.windll.user32.SetCursorPos(x, y)
            # 鼠标按下
            ctypes.windll.user32.mouse_event(2, 0, 0, 0, 0)
            # 短暂延迟
            time.sleep(0.05)
            # 鼠标释放
            ctypes.windll.user32.mouse_event(4, 0, 0, 0, 0)
            print(f"已在位置 ({x}, {y}) 点击")
        except Exception as e:
            print(f"点击位置 ({x}, {y}) 失败: {e}")
    
    def start_monitoring(self):
        """
        开始监控颜色变化
        """
        self.monitoring = True
        print(f"开始监控位置 {self.check_position} 的颜色变化...")
        print("检测到红色后将点击位置", self.click_position)
        print("按键说明: 'F1' 开始, 'F2' 暂停, 'F3' 退出程序")
        
        # 设置键盘监听
        keyboard.on_press_key('F1', self.start_script)
        keyboard.on_press_key('F2', self.pause_script)
        keyboard.on_press_key('F3', self.exit_script)
        
        while self.running:
            if not self.paused:
                try:
                    # 获取当前鼠标位置
                    mouse_pos = self.get_mouse_position()
                    
                    # 获取检测位置的颜色
                    color = self.get_pixel_color(self.check_position[0], self.check_position[1])
                    if color:
                        print(f"位置 {self.check_position} 的颜色: RGB{color}, 当前鼠标位置: {mouse_pos}")
                        
                        # 检查是否为红色
                        if self.is_red_color(color):
                            print("检测到红色！执行点击操作...")
                            self.click_at_position(self.click_position[0], self.click_position[1])
                        else:
                            print("未检测到红色")
                    else:
                        print(f"无法获取颜色信息, 当前鼠标位置: {mouse_pos}")
                    
                    # 等待指定间隔
                    time.sleep(self.check_interval)
                    
                except Exception as e:
                    print(f"监控过程中发生错误: {e}")
                    time.sleep(self.check_interval)
            else:
                # 暂停状态下短暂休眠，避免占用过多CPU
                time.sleep(0.1)
    
    def start_script(self, event=None):
        """
        开始脚本执行
        """
        if self.paused:
            self.paused = False
            print("脚本已开始运行")
    
    def pause_script(self, event=None):
        """
        暂停脚本执行
        """
        if not self.paused:
            self.paused = True
            print("脚本已暂停")
    
    def exit_script(self, event=None):
        """
        退出脚本
        """
        print("正在退出程序...")
        self.running = False
        self.monitoring = False
    
    def stop_monitoring(self):
        """
        停止监控
        """
        self.monitoring = False
        self.running = False
        print("已停止监控")

def main():
    print("正在初始化脚本...")
    detector = ColorDetector()
    
    try:
        # 开始监控
        detector.start_monitoring()
    except KeyboardInterrupt:
        print("\n程序被用户中断")
    except Exception as e:
        print(f"程序运行出错: {e}")
    finally:
        detector.stop_monitoring()
        print("程序已退出")

if __name__ == "__main__":
    main()
