import tkinter as tk                       
from tkinter import messagebox              # 导入 messagebox 模块，用于弹出错误提示对话框
import random
import string                               
import os                                   

try:                                        
    import pygame                           
    PYGAME_AVAILABLE = True                 
except ImportError:                         
    PYGAME_AVAILABLE = False                

class KeyGeneratorApp:                      # 定义一个类，封装整个密钥生成器应用
    def __init__(self, root):               # 类的初始化方法，接收主窗口对象 root
        self.root = root                    # 将主窗口对象保存为实例变量，方便其他地方调用
        self.root.title("变体 10 - 密钥生成器")
        self.root.geometry("600x400")       
        self.root.resizable(False, False)   

        self.bg_image = None                # 初始化背景图片变量（防止后续报错）
        self.canvas = tk.Canvas(root, width=600, height=400, highlightthickness=0) 
        self.canvas.pack(fill="both", expand=True) # 将画布填充到整个窗口，并允许随窗口缩放
        
        if os.path.exists("bg.png"):       
            try:                            
                self.bg_image = tk.PhotoImage(file="bg.png") # 读取背景图片文件
                self.canvas.create_image(0, 0, image=self.bg_image, anchor="nw") # 将图片放置在画布左上角西北方
            except Exception as e:          # 如果图片损坏或格式不对
                print(f"背景图片加载失败: {e}") # 在控制台打印错误信息
                self.canvas.configure(bg="#1e1e1e") # 如果加载失败，将画布背景色设置为深灰色
        else:                             
            self.canvas.configure(bg="#1e1e1e") 

        self.play_music()                   # 调用类内部的 play_music 方法，开始播放背景音乐
        self.setup_ui()                     # 调用类内部的 setup_ui 方法，开始绘制界面元素

    def play_music(self):                  
        if not PYGAME_AVAILABLE:            
            return                         
        try:                               
            pygame.mixer.init()             # 初始化 pygame 的混音器（声音模块）
            if os.path.exists("music.mp3"): 
                pygame.mixer.music.load("music.mp3") # 加载 mp3 音乐文件
                pygame.mixer.music.set_volume(0.3) 
                pygame.mixer.music.play(-1) 
            elif os.path.exists("music.wav"): # 如果没有 mp3，检查是否存在 music.wav 文件
                pygame.mixer.music.load("music.wav") # 加载 wav 音乐文件
                pygame.mixer.music.set_volume(0.3) 
                pygame.mixer.music.play(-1) 
        except Exception as e:              # 如果音乐播放过程中出现错误
            print(f"音乐播放失败: {e}")     # 在控制台打印错误信息，但不影响界面运行

    def setup_ui(self):                     # 定义设置界面 UI 的方法
        font_title = ("Courier New", 18, "bold") 
        font_normal = ("Courier New", 12)      
        fg_color = "#00FF00"                
        bg_color = "#1e1e1e"                

        self.canvas.create_text(300, 50, text="VARIANT 10: SECURE KEYGEN", fill=fg_color, font=font_title)
        self.canvas.create_text(300, 90, text="输入 6 位数字 (例如 111111):", fill="#FFFFFF", font=font_normal) 

        self.entry_input = tk.Entry(self.root, font=("Courier New", 14), width=15, justify="center", bg="#333333", fg=fg_color, insertbackground=fg_color) # 创建一个输入框，深灰背景，绿色文字，绿色光标，居中对齐
        self.entry_input.insert(0, "111111") 
        self.canvas.create_window(300, 130, window=self.entry_input) 

        self.btn_generate = tk.Button(self.root, text="[ 生成密钥 ]", font=("Courier New", 12, "bold"), bg="#4CAF50", fg="white", cursor="hand2", command=self.generate_key) # 创建生成按钮，绿色背景，鼠标悬停变小手，点击时调用 generate_key 方法
        self.canvas.create_window(300, 180, window=self.btn_generate) # 将按钮放置在画布的坐标(300,180)处

        self.text_output = tk.Text(self.root, height=2, width=30, font=("Courier New", 16, "bold"), bg="#000000", fg="#00FF00", bd=0, highlightthickness=1, highlightbackground=fg_color) # 创建输出文本框，黑底绿字，用于显示结果
        self.text_output.place(x=120, y=240) 

    def generate_key(self):                 # 定义核心算法：生成密钥的方法
        user_input = self.entry_input.get().strip() 
        
        if not user_input.isdigit() or len(user_input) != 6: 
            messagebox.showerror("输入错误", "请输入恰好 6 位纯数字！\n示例: 111111") 
            return                          

        part_front = user_input[:3]         
        part_back = user_input[3:]          

        def shuffle_str(s):                 # 定义一个内部函数，用于打乱字符串的顺序
            chars = list(s)                  tuple（）
            random.shuffle(chars)           
            return "".join(chars)           

        shuffled_back = shuffle_str(part_back) 
        letters_1 = "".join(random.choices(string.ascii_uppercase, k=2)) # 从 A-Z 大写字母中随机抽取 2 个字母，并拼成字符串
        block1_num = shuffled_back          
        block1 = block1_num + letters_1     

        shuffled_front = shuffle_str(part_front) 
        letters_2 = "".join(random.choices(string.ascii_uppercase, k=2)) 
        block2_num = shuffled_front         
        block2 = block2_num + letters_2     

        try:                               
            sum_result = int(block1_num) + int(block2_num) # 将区块1的数字和区块2的数字转为整数并相加，
            block3 = str(sum_result).zfill(4) 
        except ValueError:                  # 如果转换整数时发生错误（理论上前面已验证过纯数字，这里是双重保险）
            block3 = "0000"                 # 发生错误时，直接给区块3赋值为

        final_key = f"{block1}-{block2}-{block3}" #  将三个区块用 "-" 连接起来，形成最终密钥格式

        self.text_output.delete(1.0, tk.END) # 清空输出文本框中的所有旧内容 (从第1行第0列清空到结尾)
        self.text_output.insert(tk.END, final_key) # 将生成好的 final_key 插入到输出文本框中

if __name__ == "__main__":                  # 判断是否作为主程序运行 (如果是被其他文件导入，则不执行)
    root = tk.Tk()                          # 实例化 Tkinter 的主窗口对象
    app = KeyGeneratorApp(root)             # 创建 KeyGeneratorApp 类的实例，传入主窗口对象
    root.mainloop()                         