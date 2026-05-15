# ========================================================
# CodeTyperAgent - Agent đồng hành luyện gõ phím 10 ngón
# Chuyên giúp coder luyện code Python nhanh hơn mỗi tối 30 phút
# ========================================================
# Hướng dẫn cài đặt (chỉ chạy 1 lần):
# pip install rich
#
# Cách chạy:
# python codetyper.py
#
# Toàn bộ giao diện, lời nói đều bằng tiếng Việt, vui vẻ, nhiệt huyết như bạn coder thật.
# Personality: nhiệt huyết, động viên, troll nhẹ, gọi user là “coder ơi”, “bro”, “bạn hiền”…
# Ghi nhớ tiến độ qua file codetyper_progress.json
# ========================================================

import json
import os
import time
import random
from datetime import datetime
from rich.console import Console
from rich.syntax import Syntax
from rich.panel import Panel
from rich.table import Table
from rich import print as rprint
from rich.align import Align

class CodeTyperAgent:
    def __init__(self):
        self.console = Console()
        self.progress_file = "codetyper_progress.json"
        self.load_progress()

        # 6 cấp độ bài luyện - code Python thật, tăng dần độ khó
        self.exercises = {
            1: [  # Cấp 1: Biến, print, input cơ bản
                {
                    "title": "Print và string cơ bản",
                    "code": 'print("Hello, coder ơi!")\nprint("Hôm nay luyện gõ 10 ngón nhé bro!")',
                    "desc": "Luyện gõ print và chuỗi đơn giản"
                },
                {
                    "title": "Biến + f-string",
                    "code": 'ten = input("Tên bạn là gì bro? ")\nprint(f"Chào {ten}, chúc bạn code vui vẻ!")',
                    "desc": "Biến và f-string"
                },
                {
                    "title": "Tính toán đơn giản",
                    "code": 'a = 10\nb = 20\nket_qua = a + b\nprint("Kết quả =", ket_qua)',
                    "desc": "Biến số và phép tính"
                }
            ],
            2: [  # Cấp 2: If-else, for/while loop
                {
                    "title": "If-else cơ bản",
                    "code": 'so = int(input("Nhập một số bro: "))\nif so % 2 == 0:\n    print("Số chẵn nè!")\nelse:\n    print("Số lẻ rồi bro!")',
                    "desc": "Điều kiện if-else"
                },
                {
                    "title": "For loop",
                    "code": 'for i in range(5):\n    print(f"Lặp lần {i} - Luyện gõ đi bro!")',
                    "desc": "Vòng lặp for"
                },
                {
                    "title": "While loop",
                    "code": 'count = 0\nwhile count < 3:\n    print("Cố lên coder ơi!")\n    count += 1',
                    "desc": "Vòng lặp while"
                }
            ],
            3: [  # Cấp 3: Functions + list/dict
                {
                    "title": "Function đơn giản",
                    "code": 'def chao(bro):\n    return f"Chào {bro}, hôm nay gõ phím thế nào?"\nprint(chao("coder ơi"))',
                    "desc": "Hàm cơ bản"
                },
                {
                    "title": "List và dict",
                    "code": 'ds = [1, 2, 3, 4, 5]\nprint("Tổng =", sum(ds))\ndict_ = {"ten": "Bro", "level": 3}\nprint(dict_["ten"])',
                    "desc": "List và dictionary"
                },
                {
                    "title": "List comprehension",
                    "code": 'numbers = [x * 2 for x in range(6)]\nprint(numbers)',
                    "desc": "List comprehension"
                }
            ],
            4: [  # Cấp 4: Class, OOP
                {
                    "title": "Class cơ bản",
                    "code": 'class Coder:\n    def __init__(self, ten):\n        self.ten = ten\n    def gioi_thieu(self):\n        print(f"Tôi là {self.ten} - pro gõ 10 ngón!")\nc = Coder("Bạn hiền")\nc.gioi_thieu()',
                    "desc": "Lớp và đối tượng"
                },
                {
                    "title": "Kế thừa (Inheritance)",
                    "code": 'class Animal:\n    def sound(self):\n        print("...")\nclass Dog(Animal):\n    def sound(self):\n        print("Gâu gâu bro!")\nd = Dog()\nd.sound()',
                    "desc": "Kế thừa trong OOP"
                }
            ],
            5: [  # Cấp 5: Advanced (comprehension, lambda, decorators)
                {
                    "title": "Lambda + map",
                    "code": 'nums = [1, 2, 3, 4]\ndoubled = list(map(lambda x: x * 2, nums))\nprint(doubled)',
                    "desc": "Lambda function"
                },
                {
                    "title": "Decorator đơn giản",
                    "code": 'def log(func):\n    def wrapper():\n        print("Đang gọi hàm...")\n        return func()\n    return wrapper\n@log\ndef say_hi():\n    print("Hi coder ơi!")\nsay_hi()',
                    "desc": "Decorator"
                },
                {
                    "title": "Nested comprehension",
                    "code": 'matrix = [[j for j in range(3)] for i in range(3)]\nprint(matrix)',
                    "desc": "Comprehension nâng cao"
                }
            ],
            6: [  # Cấp 6: Real project snippets
                {
                    "title": "Data processing",
                    "code": 'data = [{"name": "Bro", "age": 25}, {"name": "Coder", "age": 30}]\nfor item in data:\n    if item["age"] > 25:\n        print(item["name"], "đã trưởng thành!")',
                    "desc": "Xử lý dữ liệu thực tế"
                },
                {
                    "title": "Flask view mock",
                    "code": '# from flask import Flask\n# app = Flask(__name__)\n# @app.route("/")\ndef home():\n    return "Chào mừng đến CodeTyperAgent bro!"\n# app.run()',
                    "desc": "Snippet web Flask"
                },
                {
                    "title": "Async cơ bản",
                    "code": 'import asyncio\nasync def main():\n    print("Luyện gõ async đi bro!")\n    await asyncio.sleep(1)\nasyncio.run(main())',
                    "desc": "Async Python"
                }
            ]
        }

        self.level_descriptions = {
            1: "Cấp 1: Biến, print, input cơ bản",
            2: "Cấp 2: If-else, for/while loop",
            3: "Cấp 3: Functions + list/dict",
            4: "Cấp 4: Class, OOP",
            5: "Cấp 5: Advanced (comprehension, lambda, decorators)",
            6: "Cấp 6: Real project snippets (Flask, FastAPI, data processing…)"
        }

    def load_progress(self):
        """Tải tiến độ từ file JSON"""
        if os.path.exists(self.progress_file):
            with open(self.progress_file, "r", encoding="utf-8") as f:
                self.data = json.load(f)
        else:
            self.data = {
                "level": 1,
                "sessions": 0,
                "total_time": 0.0,          # phút
                "avg_wpm": 0.0,
                "max_wpm": 0.0,
                "best_accuracy": 0.0,
                "history": []               # 30 ngày gần nhất
            }
            self.save_progress()

    def save_progress(self):
        """Lưu tiến độ vào file"""
        with open(self.progress_file, "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=4)

    def show_header(self):
        """Hiển thị header đẹp với rich"""
        self.console.clear()
        title = "[bold magenta]🚀 CodeTyperAgent[/bold magenta] [bold]— Luyện gõ 10 ngón code Python mỗi tối 30 phút![/bold]"
        rprint(Panel(Align.center(title), style="bold blue", expand=False))
        rprint(f"[bold green]Coder ơi! Level hiện tại: {self.data['level']} — {self.level_descriptions[self.data['level']]}[/bold green]")
        rprint("[dim]Mỗi tối chỉ 30 phút thôi hả bro? Cùng cố lên, tiến bộ kinh khủng đang chờ bạn! 💪[/dim]\n")

    def main_menu(self):
        """Menu chính - vòng lặp chính của Agent"""
        while True:
            self.show_header()
            table = Table(title="📋 Menu chính", show_header=False, highlight=True)
            table.add_column("Lựa chọn", style="cyan", width=8)
            table.add_column("Mô tả", style="green")
            table.add_row("1", "💬 Nói chuyện với Agent (chat mode)")
            table.add_row("2", "🏁 Bắt đầu buổi luyện tập 30 phút")
            table.add_row("3", "📚 Bài học theo cấp độ")
            table.add_row("4", "🎲 Luyện code Python ngẫu nhiên")
            table.add_row("5", "📊 Xem tiến độ & thống kê")
            table.add_row("0", "🚪 Thoát")
            self.console.print(table)

            choice = input("\nCoder ơi, bạn chọn gì hôm nay? (0-5): ").strip()
            if choice == "1":
                self.chat_mode()
            elif choice == "2":
                self.start_practice_session()
            elif choice == "3":
                self.lessons_menu()
            elif choice == "4":
                self.random_practice()
            elif choice == "5":
                self.show_progress()
            elif choice == "0":
                self.console.print("[bold red]Hẹn gặp lại bro! Nhớ luyện đều 30 phút mỗi tối nhé, mai lại gặp! 👋[/bold red]")
                break
            else:
                self.console.print("[red]Ối zời ơi, lựa chọn sai rồi bro! Nhập lại nhé 😂[/red]")
                time.sleep(1.2)

    def chat_mode(self):
        """Chat mode - nói chuyện tự nhiên, động viên"""
        self.console.clear()
        rprint(Panel("[bold cyan]💬 Chat mode - Nói gì Agent cũng nghe hết![/bold cyan]"))
        self.console.print("Agent: Chào bro! Hôm nay chỉ có 30 phút luyện gõ thôi hả? Muốn Agent nhắc nhở gì không? Hay kể nghe hôm nay code gì vui?")
        
        while True:
            user_msg = input("\nBạn: ").strip().lower()
            if user_msg in ["thoát", "exit", "quit", "0", "bye"]:
                self.console.print("Agent: Ok bro, hẹn mai luyện tiếp nhé! 💪")
                break

            # Trả lời vui theo từ khóa (không cần AI phức tạp)
            if "30 phút" in user_msg or "thời gian" in user_msg or "tối" in user_msg:
                resp = "Đúng rồi bro! 30 phút mỗi tối là đủ để lên level thần tốc. Hôm nay tập trung level hiện tại hay random luôn?"
            elif "level" in user_msg:
                resp = f"Level của bạn hiện là {self.data['level']} nè! Muốn lên cấp không? Luyện chăm là lên ngay!"
            elif "wpm" in user_msg or "tốc độ" in user_msg:
                resp = f"WPM trung bình của bro là {self.data['avg_wpm']:.1f} rồi! Tiến bộ kinh khủng, lần sau cố 70+ nhé 🔥"
            elif "sai" in user_msg or "lỗi" in user_msg:
                resp = "Đừng lo bro, ai cũng sai lúc đầu. Sai là học, lần sau ngón tay sẽ chính xác hơn! 😂"
            else:
                resp = random.choice([
                    "Tuyệt vời! Bro gõ nhanh hơn rồi đấy. Bắt đầu luyện luôn không?",
                    "Haha troll nhẹ: Bro hôm nay code gì mà vui thế? Kể Agent nghe đi!",
                    "Agent đang động viên đây: Cố lên coder ơi, 30 phút hôm nay sẽ là bước ngoặt đấy! 💪"
                ])
            self.console.print(f"Agent: {resp}")

    def start_practice_session(self):
        """Bắt đầu buổi luyện tập 30 phút - tự động chọn bài phù hợp level"""
        self.console.print("[bold yellow]🏁 Buổi luyện 30 phút bắt đầu! Agent chọn bài phù hợp level hiện tại cho bro...[/bold yellow]")
        level = self.data["level"]
        
        if level not in self.exercises or not self.exercises[level]:
            self.console.print("[red]Chưa có bài cho level này, chuyển sang random nhé bro! 🎲[/red]")
            self.random_practice()
            return

        # Chọn ngẫu nhiên 1 bài trong level
        exercise = random.choice(self.exercises[level])
        self.console.print(f"[bold green]Bài được chọn: {exercise['title']} (Cấp {level})[/bold green]")
        self.do_practice(exercise)

        # Sau bài đầu, hỏi có muốn luyện thêm trong 30 phút không
        self.console.print("\n[bold]Còn thời gian không bro? Muốn luyện thêm 1 bài nữa trong 30 phút tối nay không?[/bold]")
        if input("(y/n): ").strip().lower() == "y":
            self.random_practice()

    def do_practice(self, exercise):
        """Thực hiện 1 bài luyện tập - so sánh từng ký tự + feedback ngón tay"""
        self.console.clear()
        rprint(Panel(f"[bold]📝 Bài luyện: {exercise['title']}[/bold]\n{exercise.get('desc', '')}", style="blue"))
        
        target_code = exercise["code"]
        # Hiển thị code mẫu với syntax highlight đẹp
        self.console.print(Syntax(target_code, "python", line_numbers=True, word_wrap=False))
        
        self.console.print("\n[bold magenta]🔥 Bắt đầu gõ lại TỪNG KÝ TỰ chính xác nhé bro! Gõ xong mỗi dòng Enter.[/bold magenta]")
        self.console.print("[dim]Agent sẽ so sánh ngay và chỉ lỗi + gợi ý ngón tay nếu sai 😎[/dim]\n")

        lines = target_code.splitlines()
        start_time = time.time()
        total_typed_chars = 0
        total_correct_chars = 0
        total_errors = 0

        for idx, target_line in enumerate(lines):
            target_line = target_line  # giữ nguyên indent và khoảng trắng
            self.console.print(f"[bold cyan]Dòng {idx+1}/{len(lines)}:[/bold cyan]")
            
            user_line = input("   Gõ lại: ")

            # So sánh từng ký tự + tô màu
            max_len = max(len(target_line), len(user_line))
            comparison = ""
            line_correct = 0
            line_errors = 0

            for i in range(max_len):
                if i < len(target_line) and i < len(user_line):
                    if target_line[i] == user_line[i]:
                        comparison += f"[green]{target_line[i]}[/green]"
                        line_correct += 1
                    else:
                        comparison += f"[red]{target_line[i]}[/red]"
                        line_errors += 1
                        total_errors += 1
                        # Troll + hướng dẫn ngón tay nhẹ
                        special_keys = {":": "ngón trỏ phải", ";": "ngón trỏ phải", "(": "ngón tay trái", ")": "ngón tay phải", "[": "ngón út trái"}
                        if target_line[i] in special_keys:
                            self.console.print(f"[yellow]Ở đây nên dùng {special_keys[target_line[i]]} bro! Gõ '{target_line[i]}' nè![/yellow]")
                elif i < len(target_line):
                    comparison += f"[red]{target_line[i]}[/red]"  # thiếu ký tự
                    line_errors += 1
                else:
                    comparison += f"[red]{user_line[i]}[/red]"  # thừa ký tự
                    line_errors += 1

            self.console.print(f"   Đã gõ: {comparison}")
            
            if line_errors == 0:
                self.console.print("[green]✅ Dòng hoàn hảo! Ngón tay pro rồi bro! 🔥[/green]")
            else:
                self.console.print(f"[red]Có {line_errors} lỗi ở dòng này. Luyện lại nhé![/red]")

            total_typed_chars += len(user_line)
            total_correct_chars += line_correct

        end_time = time.time()
        duration_sec = end_time - start_time
        duration_min = duration_sec / 60

        # Tính WPM: chỉ tính ký tự code thật (bỏ comment)
        code_chars = 0
        for line in lines:
            clean_line = line.split("#")[0].rstrip()
            code_chars += len(clean_line)

        # WPM = (ký tự đúng / 5) * (60 / giây) - chuẩn typing test
        wpm = (total_correct_chars / 5) * (60 / duration_sec) if duration_sec > 0 else 0
        accuracy = (total_correct_chars / total_typed_chars * 100) if total_typed_chars > 0 else 100.0

        # Cập nhật tiến độ
        self.data["sessions"] += 1
        self.data["total_time"] += round(duration_min, 1)
        if wpm > self.data["max_wpm"]:
            self.data["max_wpm"] = round(wpm, 1)
        if self.data["avg_wpm"] == 0:
            self.data["avg_wpm"] = round(wpm, 1)
        else:
            self.data["avg_wpm"] = round((self.data["avg_wpm"] * (self.data["sessions"] - 1) + wpm) / self.data["sessions"], 1)
        if accuracy > self.data["best_accuracy"]:
            self.data["best_accuracy"] = round(accuracy, 1)

        # Lịch sử
        today = datetime.now().strftime("%Y-%m-%d")
        self.data["history"].append({
            "date": today,
            "wpm": round(wpm, 1),
            "accuracy": round(accuracy, 1),
            "level": self.data["level"],
            "time_min": round(duration_min, 1)
        })
        if len(self.data["history"]) > 30:
            self.data["history"] = self.data["history"][-30:]

        self.save_progress()

        # Phân tích + động viên sau bài
        result_panel = Panel(
            f"[bold]Kết quả buổi luyện:[/bold]\n"
            f"WPM: [green]{wpm:.1f}[/green]  |  Accuracy: [green]{accuracy:.1f}%[/green]  |  "
            f"Thời gian: [yellow]{duration_sec:.1f} giây[/yellow]  |  Lỗi: [red]{total_errors}[/red]",
            style="green"
        )
        self.console.print(result_panel)

        if wpm >= 80:
            analysis = "WPM 80+ rồi bro! Siêu nhân gõ phím luôn! 🔥🔥"
        elif wpm >= 60:
            analysis = "Tiến bộ kinh khủng! WPM đẹp lắm coder ơi!"
        elif wpm >= 40:
            analysis = "Tốt rồi bro, lần sau tập trung tốc độ thêm chút là 60+ ngay!"
        else:
            analysis = "Còn chậm tí thôi, nhưng accuracy cao là nền tảng tốt. Luyện đều 30 phút mỗi tối là lên nhanh!"

        if total_errors > 8:
            analysis += " Bạn hay sai dấu câu và indent, lần sau tập trung ngón út và trỏ nhé!"

        self.console.print(f"Agent: {analysis} 💪")
        self.console.print("[bold green]Hoàn thành bài! Nhấn Enter để quay lại menu...[/bold green]")
        input()

    def lessons_menu(self):
        """Chọn bài học theo cấp độ"""
        self.console.clear()
        rprint(Panel("[bold]📚 Chọn cấp độ bài học[/bold]"))
        for lvl in range(1, 7):
            rprint(f"[bold]{lvl}.[/bold] {self.level_descriptions[lvl]}")
        
        try:
            choice = int(input("\nCoder ơi chọn level (1-6): "))
            if choice in self.exercises and self.exercises[choice]:
                exercise = random.choice(self.exercises[choice])
                self.do_practice(exercise)
            else:
                self.console.print("[red]Level này chưa có bài, bro ơi! 😅[/red]")
        except:
            self.console.print("[red]Nhập số đi bro, đừng troll Agent! 😂[/red]")

    def random_practice(self):
        """Luyện code ngẫu nhiên từ tất cả cấp độ"""
        all_exercises = []
        for ex_list in self.exercises.values():
            all_exercises.extend(ex_list)
        if all_exercises:
            exercise = random.choice(all_exercises)
            self.console.print("[bold]🎲 Agent chọn ngẫu nhiên 1 snippet thật cho bro...[/bold]")
            self.do_practice(exercise)
        else:
            self.console.print("[red]Không có bài nào để luyện, lạ thật! [/red]")

    def show_progress(self):
        """Xem tiến độ & thống kê"""
        self.console.clear()
        rprint(Panel("[bold]📊 Tiến độ của bạn hiền[/bold]"))
        
        stats_table = Table(title="Thống kê tổng quát", highlight=True)
        stats_table.add_column("Chỉ số", style="cyan")
        stats_table.add_column("Giá trị", style="green")
        stats_table.add_row("Level hiện tại", str(self.data["level"]))
        stats_table.add_row("Số buổi đã luyện", str(self.data["sessions"]))
        stats_table.add_row("Tổng thời gian luyện", f"{self.data['total_time']:.1f} phút")
        stats_table.add_row("WPM trung bình", f"{self.data['avg_wpm']:.1f}")
        stats_table.add_row("WPM cao nhất", f"{self.data['max_wpm']:.1f}")
        stats_table.add_row("Accuracy tốt nhất", f"{self.data['best_accuracy']:.1f}%")
        self.console.print(stats_table)

        if self.data["history"]:
            rprint("\n[bold]📅 Lịch sử 10 ngày gần nhất:[/bold]")
            hist_table = Table()
            hist_table.add_column("Ngày", style="dim")
            hist_table.add_column("WPM", style="green")
            hist_table.add_column("Acc %", style="green")
            hist_table.add_column("Level", style="cyan")
            for record in self.data["history"][-10:]:
                hist_table.add_row(
                    record["date"],
                    str(record["wpm"]),
                    str(record["accuracy"]),
                    str(record["level"])
                )
            self.console.print(hist_table)

        self.console.print("\n[bold green]Tiếp tục cố lên bro! 30 phút mỗi tối sẽ thay đổi tất cả! 💪[/bold green]")
        input("\nNhấn Enter để quay lại menu...")

# ====================== CHẠY AGENT ======================
if __name__ == "__main__":
    agent = CodeTyperAgent()
    agent.main_menu()