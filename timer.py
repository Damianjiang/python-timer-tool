import time
import sys
from datetime import datetime, timedelta

class Timer:
    def __init__(self):
        self.start_time = None
        self.end_time = None
        self.is_running = False
        
    def countdown(self, hours=0, minutes=0, seconds=0):
        total_seconds = hours * 3600 + minutes * 60 + seconds
        if total_seconds <= 0:
            print("错误：时间必须大于0")
            return
            
        print(f"\n倒计时开始: {hours:02d}:{minutes:02d}:{seconds:02d}")
        print("按 Ctrl+C 停止计时器\n")
        
        try:
            while total_seconds > 0:
                hrs = total_seconds // 3600
                mins = (total_seconds % 3600) // 60
                secs = total_seconds % 60
                print(f"\r剩余时间: {hrs:02d}:{mins:02d}:{secs:02d}", end="", flush=True)
                time.sleep(1)
                total_seconds -= 1
                
            print("\n\n⏰ 时间到！")
            self.play_notification()
            
        except KeyboardInterrupt:
            print("\n\n计时器已停止")
            
    def stopwatch(self):
        print("\n秒表已启动")
        print("按 Ctrl+C 停止计时器\n")
        
        start = time.time()
        try:
            while True:
                elapsed = time.time() - start
                hrs = int(elapsed // 3600)
                mins = int((elapsed % 3600) // 60)
                secs = int(elapsed % 60)
                millis = int((elapsed - int(elapsed)) * 100)
                print(f"\r经过时间: {hrs:02d}:{mins:02d}:{secs:02d}.{millis:02d}", end="", flush=True)
                time.sleep(0.01)
                
        except KeyboardInterrupt:
            print("\n\n秒表已停止")
            elapsed = time.time() - start
            hrs = int(elapsed // 3600)
            mins = int((elapsed % 3600) // 60)
            secs = int(elapsed % 60)
            print(f"最终时间: {hrs:02d}:{mins:02d}:{secs:02d}")
            
    def play_notification(self):
        try:
            import winsound
            winsound.Beep(1000, 500)
        except:
            print("\a")
            
    def pomodoro(self, work_minutes=25, break_minutes=5, cycles=4):
        print(f"\n番茄钟开始: 工作 {work_minutes} 分钟，休息 {break_minutes} 分钟")
        print(f"总共 {cycles} 个循环\n")
        
        for cycle in range(1, cycles + 1):
            print(f"=== 第 {cycle}/{cycles} 个循环 ===")
            print("工作时间")
            self.countdown(minutes=work_minutes)
            
            if cycle < cycles:
                print("\n休息时间！")
                self.countdown(minutes=break_minutes)
                print("\n休息结束，继续工作\n")
            else:
                print("\n🎉 所有循环完成！")
                
def parse_time_input(time_str):
    parts = time_str.split(':')
    if len(parts) == 3:
        return int(parts[0]), int(parts[1]), int(parts[2])
    elif len(parts) == 2:
        return 0, int(parts[0]), int(parts[1])
    elif len(parts) == 1:
        return 0, 0, int(parts[0])
    return None, None, None

def main():
    print("=" * 50)
    print("Python 计时器工具")
    print("=" * 50)
    print("\n功能选项:")
    print("1. 倒计时")
    print("2. 秒表")
    print("3. 番茄钟")
    print("4. 退出")
    
    timer = Timer()
    
    while True:
        try:
            choice = input("\n请选择功能 (1-4): ").strip()
            
            if choice == '1':
                time_input = input("请输入时间 (HH:MM:SS 或 MM:SS 或 SS): ").strip()
                hours, minutes, seconds = parse_time_input(time_input)
                if hours is not None:
                    timer.countdown(hours, minutes, seconds)
                else:
                    print("时间格式错误")
                    
            elif choice == '2':
                timer.stopwatch()
                
            elif choice == '3':
                try:
                    work = int(input("工作时长(分钟，默认25): ").strip() or "25")
                    break_time = int(input("休息时长(分钟，默认5): ").strip() or "5")
                    cycles = int(input("循环次数(默认4): ").strip() or "4")
                    timer.pomodoro(work, break_time, cycles)
                except ValueError:
                    print("输入无效，使用默认值")
                    timer.pomodoro()
                    
            elif choice == '4':
                print("\n感谢使用！再见👋")
                break
                
            else:
                print("无效选择，请输入 1-4")
                
        except KeyboardInterrupt:
            print("\n\n程序已退出")
            break

if __name__ == "__main__":
    main()
