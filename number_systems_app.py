import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import json
import random


class NumberSystemsLearningApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Number Systems Learning Platform")
        self.root.geometry("1000x700")
        self.root.configure(bg="#f0f4f8")

        # User progress tracking
        self.score = 0
        self.total_questions = 0
        self.current_lesson = 0

        # Style configuration
        self.configure_styles()

        # Create main container
        self.main_container = tk.Frame(root, bg="#f0f4f8")
        self.main_container.pack(fill=tk.BOTH, expand=True)

        # Create navigation bar
        self.create_navbar()

        # Create content area
        self.content_frame = tk.Frame(self.main_container, bg="#ffffff", relief=tk.FLAT)
        self.content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        # Show home page by default
        self.show_home()

    def configure_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Nav.TButton', font=('Arial', 10, 'bold'), padding=10)
        style.configure('Title.TLabel', font=('Arial', 24, 'bold'), background='#ffffff', foreground='#2c3e50')
        style.configure('Heading.TLabel', font=('Arial', 16, 'bold'), background='#ffffff', foreground='#34495e')
        style.configure('Body.TLabel', font=('Arial', 11), background='#ffffff', foreground='#555555')

    def create_navbar(self):
        navbar = tk.Frame(self.main_container, bg="#2c3e50", height=60)
        navbar.pack(fill=tk.X)

        title_label = tk.Label(navbar, text="📚 Number Systems Learning",
                               font=('Arial', 16, 'bold'), bg="#2c3e50", fg="white")
        title_label.pack(side=tk.LEFT, padx=20, pady=15)

        buttons_frame = tk.Frame(navbar, bg="#2c3e50")
        buttons_frame.pack(side=tk.RIGHT, padx=20)

        nav_buttons = [
            ("Home", self.show_home),
            ("Lessons", self.show_lessons),
            ("Converter", self.show_converter),
            ("Practice", self.show_practice),
            ("Progress", self.show_progress)
        ]

        for text, command in nav_buttons:
            btn = tk.Button(buttons_frame, text=text, command=command,
                            font=('Arial', 10, 'bold'), bg="#3498db", fg="white",
                            relief=tk.FLAT, padx=15, pady=8, cursor="hand2")
            btn.pack(side=tk.LEFT, padx=5)
            btn.bind("<Enter>", lambda e, b=btn: b.configure(bg="#2980b9"))
            btn.bind("<Leave>", lambda e, b=btn: b.configure(bg="#3498db"))

    def clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def show_home(self):
        self.clear_content()

        # Welcome section
        welcome_frame = tk.Frame(self.content_frame, bg="#ffffff")
        welcome_frame.pack(pady=30)

        title = ttk.Label(welcome_frame, text="Welcome to Number Systems Learning!",
                          style='Title.TLabel')
        title.pack(pady=10)

        subtitle = tk.Label(welcome_frame,
                            text="Master the fundamentals of Binary, Octal, Decimal, and Hexadecimal systems",
                            font=('Arial', 12), bg="#ffffff", fg="#7f8c8d")
        subtitle.pack(pady=5)

        # Feature cards
        cards_frame = tk.Frame(self.content_frame, bg="#ffffff")
        cards_frame.pack(pady=20)

        features = [
            ("📖 Comprehensive Lessons", "Learn from basics to advanced concepts", "#3498db"),
            ("🔄 Interactive Converter", "Convert between number systems easily", "#2ecc71"),
            ("✏️ Practice Quizzes", "Test your knowledge with questions", "#e74c3c"),
            ("📊 Track Progress", "Monitor your learning journey", "#f39c12")
        ]

        for i, (title, desc, color) in enumerate(features):
            card = tk.Frame(cards_frame, bg=color, relief=tk.RAISED, bd=2)
            card.grid(row=i // 2, column=i % 2, padx=15, pady=15, sticky="nsew")

            card_title = tk.Label(card, text=title, font=('Arial', 14, 'bold'),
                                  bg=color, fg="white")
            card_title.pack(pady=10, padx=20)

            card_desc = tk.Label(card, text=desc, font=('Arial', 10),
                                 bg=color, fg="white", wraplength=200)
            card_desc.pack(pady=15, padx=20)

        # Get started button
        start_btn = tk.Button(self.content_frame, text="Start Learning →",
                              font=('Arial', 14, 'bold'), bg="#27ae60", fg="white",
                              relief=tk.FLAT, padx=30, pady=15, cursor="hand2",
                              command=self.show_lessons)
        start_btn.pack(pady=30)

    def show_lessons(self):
        self.clear_content()

        title = ttk.Label(self.content_frame, text="📖 Number Systems Lessons",
                          style='Title.TLabel')
        title.pack(pady=20)

        # Create notebook for lessons
        notebook = ttk.Notebook(self.content_frame)
        notebook.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        lessons = [
            ("Introduction", self.get_intro_lesson()),
            ("Decimal System", self.get_decimal_lesson()),
            ("Binary System", self.get_binary_lesson()),
            ("Octal System", self.get_octal_lesson()),
            ("Hexadecimal System", self.get_hex_lesson()),
            ("Conversions", self.get_conversion_lesson())
        ]

        for title, content in lessons:
            frame = tk.Frame(notebook, bg="#ffffff")
            notebook.add(frame, text=title)

            text_widget = scrolledtext.ScrolledText(frame, wrap=tk.WORD,
                                                    font=('Arial', 11),
                                                    bg="#ffffff", fg="#2c3e50",
                                                    padx=20, pady=20)
            text_widget.pack(fill=tk.BOTH, expand=True)
            text_widget.insert(tk.END, content)
            text_widget.configure(state='disabled')

    def get_intro_lesson(self):
        return """INTRODUCTION TO NUMBER SYSTEMS

What is a Number System?
A number system is a way of representing numbers using a specific set of symbols or digits. Different number systems use different bases (radix) to represent values.

Why Learn Number Systems?
• Understanding how computers process data
• Essential for programming and computer science
• Used in digital electronics and networking
• Helps in understanding memory addresses and data encoding

The Four Main Number Systems:

1. DECIMAL (Base-10)
   • Uses digits: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9
   • Most common system used by humans
   • Example: 125, 4096, 999

2. BINARY (Base-2)
   • Uses digits: 0, 1
   • Language of computers
   • Example: 1010, 11111, 1001

3. OCTAL (Base-8)
   • Uses digits: 0, 1, 2, 3, 4, 5, 6, 7
   • Used in Unix file permissions
   • Example: 127, 755, 644

4. HEXADECIMAL (Base-16)
   • Uses: 0-9 and A-F (where A=10, B=11, C=12, D=13, E=14, F=15)
   • Used for memory addresses, colors in web design
   • Example: 2F, A3, FF

Key Concepts:
• Base/Radix: The number of unique digits used in a system
• Position Value: Each position has a value based on the base
• Place Value: (Base)^(Position) starting from right (position 0)

Example of Place Values in Decimal (Base-10):
1000s | 100s | 10s | 1s
  10³ | 10² | 10¹ | 10⁰

The number 1234 means:
1×10³ + 2×10² + 3×10¹ + 4×10⁰ = 1000 + 200 + 30 + 4 = 1234
"""

    def get_decimal_lesson(self):
        return """DECIMAL NUMBER SYSTEM (Base-10)

Overview:
The decimal system is the most widely used number system. It's called "base-10" because it uses 10 different digits (0-9).

Digits: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9

How It Works:
Each position in a decimal number represents a power of 10.

Position Values (right to left):
Position:  ...  4     3     2     1     0
Value:     ... 10⁴   10³   10²   10¹   10⁰
           ... 10000 1000  100   10    1

Example: Breaking down 3,457
  3×1000 = 3000
  4×100  = 400
  5×10   = 50
  7×1    = 7
  Total  = 3457

Real-World Applications:
• Everyday counting and calculations
• Money and financial systems
• Measurements (metric system)
• Time (partially - hours and minutes)
• Scientific calculations

Important Properties:
• After 9, we add another digit place (carry over)
• Zero is a placeholder and has value in different positions
• Decimal point separates whole numbers from fractions

Practice Examples:
1. 725 = 7×100 + 2×10 + 5×1
2. 9,043 = 9×1000 + 0×100 + 4×10 + 3×1
3. 50,006 = 5×10000 + 0×1000 + 0×100 + 0×10 + 6×1

Fun Fact:
The decimal system likely developed because humans have 10 fingers, making it natural for counting!
"""

    def get_binary_lesson(self):
        return """BINARY NUMBER SYSTEM (Base-2)

Overview:
Binary is the fundamental language of computers. It uses only two digits: 0 and 1, representing OFF and ON states in electronic circuits.

Digits: 0, 1

How It Works:
Each position represents a power of 2.

Position Values (right to left):
Position:  7    6    5    4    3    2    1    0
Value:     2⁷   2⁶   2⁵   2⁴   2³   2²   2¹   2⁰
           128  64   32   16   8    4    2    1

Example: Binary 1011 to Decimal
  1×2³ = 1×8 = 8
  0×2² = 0×4 = 0
  1×2¹ = 1×2 = 2
  1×2⁰ = 1×1 = 1
  Total = 11 (in decimal)

Converting Decimal to Binary:
Method: Divide by 2 repeatedly and record remainders

Example: Convert 13 to binary
  13 ÷ 2 = 6 remainder 1  ↓
   6 ÷ 2 = 3 remainder 0  ↓
   3 ÷ 2 = 1 remainder 1  ↓
   1 ÷ 2 = 0 remainder 1  ↓

Read from bottom to top: 1101

Real-World Applications:
• Computer programming and data storage
• Digital electronics and logic circuits
• Network protocols and IP addresses
• Data transmission and error checking
• Machine learning and AI algorithms

Important Terms:
• Bit: A single binary digit (0 or 1)
• Byte: 8 bits (e.g., 11010101)
• Nibble: 4 bits (half a byte)

Common Binary Numbers:
Decimal | Binary
   0    | 0000
   1    | 0001
   5    | 0101
   10   | 1010
   15   | 1111
   255  | 11111111

Fun Fact:
A byte (8 bits) can represent 256 different values (2⁸ = 256), from 0 to 255!
"""

    def get_octal_lesson(self):
        return """OCTAL NUMBER SYSTEM (Base-8)

Overview:
The octal system uses 8 digits and is commonly used in computing, especially in Unix/Linux file permissions and older computer systems.

Digits: 0, 1, 2, 3, 4, 5, 6, 7

How It Works:
Each position represents a power of 8.

Position Values (right to left):
Position:  4    3    2    1    0
Value:     8⁴   8³   8²   8¹   8⁰
           4096 512  64   8    1

Example: Octal 157 to Decimal
  1×8² = 1×64 = 64
  5×8¹ = 5×8  = 40
  7×8⁰ = 7×1  = 7
  Total = 111 (in decimal)

Converting Decimal to Octal:
Method: Divide by 8 repeatedly and record remainders

Example: Convert 83 to octal
  83 ÷ 8 = 10 remainder 3  ↓
  10 ÷ 8 = 1  remainder 2  ↓
   1 ÷ 8 = 0  remainder 1  ↓

Read from bottom to top: 123

Binary to Octal Conversion:
Group binary digits in sets of 3 (from right to left)

Example: Binary 11010110 to Octal
  11 010 110
  3   2   6  = 326 in octal

Octal Conversion Table:
Octal | Binary | Decimal
  0   |  000   |   0
  1   |  001   |   1
  2   |  010   |   2
  3   |  011   |   3
  4   |  100   |   4
  5   |  101   |   5
  6   |  110   |   6
  7   |  111   |   7

Real-World Applications:
• Unix/Linux file permissions (e.g., chmod 755)
• Older computer systems and assembly language
• Digital electronics
• Compact representation of binary data

File Permission Example:
chmod 755 means:
  7 (owner):   read(4) + write(2) + execute(1) = 111 in binary
  5 (group):   read(4) + execute(1) = 101 in binary
  5 (others):  read(4) + execute(1) = 101 in binary

Fun Fact:
Octal was popular in early computers because 3 binary digits fit nicely into one octal digit!
"""

    def get_hex_lesson(self):
        return """HEXADECIMAL NUMBER SYSTEM (Base-16)

Overview:
Hexadecimal (hex) is widely used in computing for representing memory addresses, colors, and binary data in a compact form.

Digits: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, A, B, C, D, E, F

Hex Letters:
  A = 10, B = 11, C = 12, D = 13, E = 14, F = 15

How It Works:
Each position represents a power of 16.

Position Values (right to left):
Position:  3     2     1     0
Value:     16³   16²   16¹   16⁰
           4096  256   16    1

Example: Hex 2F to Decimal
  2×16¹ = 2×16 = 32
  F×16⁰ = 15×1 = 15
  Total = 47 (in decimal)

Converting Decimal to Hexadecimal:
Method: Divide by 16 repeatedly and record remainders

Example: Convert 255 to hex
  255 ÷ 16 = 15 remainder 15 (F)  ↓
   15 ÷ 16 = 0  remainder 15 (F)  ↓

Result: FF

Binary to Hex Conversion:
Group binary digits in sets of 4 (from right to left)

Example: Binary 11010110 to Hex
  1101 0110
   D    6   = D6 in hex

Hexadecimal Conversion Table:
Hex | Binary | Decimal
 0  |  0000  |   0
 1  |  0001  |   1
 5  |  0101  |   5
 9  |  1001  |   9
 A  |  1010  |   10
 B  |  1011  |   11
 C  |  1100  |   12
 D  |  1101  |   13
 E  |  1110  |   14
 F  |  1111  |   15

Real-World Applications:
• Memory addresses (e.g., 0x7FFF)
• Color codes in web design (#FF5733)
• MAC addresses (AA:BB:CC:DD:EE:FF)
• Assembly language programming
• Debugging and error codes

Color Example:
#FF5733 means:
  FF (255) = Red component
  57 (87)  = Green component
  33 (51)  = Blue component

Common Hex Values:
  FF = 255 (maximum byte value)
  00 = 0 (minimum)
  10 = 16
  100 = 256

Fun Fact:
Two hex digits can represent any number from 0 to 255, making it perfect for byte representation!
"""

    def get_conversion_lesson(self):
        return """NUMBER SYSTEM CONVERSIONS

This lesson covers step-by-step methods for converting between different number systems.

═══════════════════════════════════════════════════
1. DECIMAL TO BINARY
═══════════════════════════════════════════════════

Method: Successive Division by 2
Steps:
1. Divide the decimal number by 2
2. Record the remainder (0 or 1)
3. Divide the quotient by 2
4. Repeat until quotient is 0
5. Read remainders from bottom to top

Example: Convert 25 to binary
  25 ÷ 2 = 12 remainder 1  ↓
  12 ÷ 2 = 6  remainder 0  ↓
   6 ÷ 2 = 3  remainder 0  ↓
   3 ÷ 2 = 1  remainder 1  ↓
   1 ÷ 2 = 0  remainder 1  ↓

Answer: 11001

═══════════════════════════════════════════════════
2. BINARY TO DECIMAL
═══════════════════════════════════════════════════

Method: Positional Notation
Steps:
1. Number positions from right (starting at 0)
2. Multiply each bit by 2^position
3. Sum all values

Example: Convert 1101 to decimal
  1×2³ + 1×2² + 0×2¹ + 1×2⁰
  = 8 + 4 + 0 + 1
  = 13

═══════════════════════════════════════════════════
3. DECIMAL TO OCTAL
═══════════════════════════════════════════════════

Method: Successive Division by 8
Example: Convert 156 to octal
  156 ÷ 8 = 19 remainder 4  ↓
   19 ÷ 8 = 2  remainder 3  ↓
    2 ÷ 8 = 0  remainder 2  ↓

Answer: 234

═══════════════════════════════════════════════════
4. DECIMAL TO HEXADECIMAL
═══════════════════════════════════════════════════

Method: Successive Division by 16
Example: Convert 180 to hex
  180 ÷ 16 = 11 remainder 4   ↓
   11 ÷ 16 = 0  remainder 11 (B)  ↓

Answer: B4

═══════════════════════════════════════════════════
5. BINARY TO OCTAL
═══════════════════════════════════════════════════

Method: Group by 3 bits (from right)
Example: Convert 101110 to octal
  101 110
   5   6

Answer: 56

═══════════════════════════════════════════════════
6. BINARY TO HEXADECIMAL
═══════════════════════════════════════════════════

Method: Group by 4 bits (from right)
Example: Convert 10111010 to hex
  1011 1010
   B    A

Answer: BA

═══════════════════════════════════════════════════
QUICK REFERENCE TABLE
═══════════════════════════════════════════════════

Decimal | Binary | Octal | Hex
   0    |  0000  |   0   |  0
   5    |  0101  |   5   |  5
   10   |  1010  |  12   |  A
   15   |  1111  |  17   |  F
   16   |  10000 |  20   | 10
   255  |11111111| 377   | FF

Pro Tips:
• Always double-check your conversions
• Use the converter tool to verify
• Practice with small numbers first
• Learn common conversions by heart
"""

    def show_converter(self):
        self.clear_content()

        title = ttk.Label(self.content_frame, text="🔄 Number System Converter",
                          style='Title.TLabel')
        title.pack(pady=20)

        # Converter frame
        converter_frame = tk.Frame(self.content_frame, bg="#ffffff", relief=tk.RAISED, bd=2)
        converter_frame.pack(pady=20, padx=50, fill=tk.BOTH, expand=True)

        # Input section
        input_frame = tk.Frame(converter_frame, bg="#ffffff")
        input_frame.pack(pady=20)

        tk.Label(input_frame, text="Enter Number:", font=('Arial', 12, 'bold'),
                 bg="#ffffff").grid(row=0, column=0, padx=10, pady=10, sticky='w')

        self.input_entry = tk.Entry(input_frame, font=('Arial', 14), width=30)
        self.input_entry.grid(row=0, column=1, padx=10, pady=10)

        tk.Label(input_frame, text="From:", font=('Arial', 12, 'bold'),
                 bg="#ffffff").grid(row=1, column=0, padx=10, pady=10, sticky='w')

        self.from_base = ttk.Combobox(input_frame, values=["Decimal", "Binary", "Octal", "Hexadecimal"],
                                      font=('Arial', 12), state='readonly', width=28)
        self.from_base.set("Decimal")
        self.from_base.grid(row=1, column=1, padx=10, pady=10)

        tk.Label(input_frame, text="To:", font=('Arial', 12, 'bold'),
                 bg="#ffffff").grid(row=2, column=0, padx=10, pady=10, sticky='w')

        self.to_base = ttk.Combobox(input_frame, values=["Decimal", "Binary", "Octal", "Hexadecimal"],
                                    font=('Arial', 12), state='readonly', width=28)
        self.to_base.set("Binary")
        self.to_base.grid(row=2, column=1, padx=10, pady=10)

        # Convert button
        convert_btn = tk.Button(converter_frame, text="Convert →",
                                font=('Arial', 12, 'bold'), bg="#3498db", fg="white",
                                relief=tk.FLAT, padx=20, pady=10, cursor="hand2",
                                command=self.perform_conversion)
        convert_btn.pack(pady=10)

        # Result section
        result_frame = tk.Frame(converter_frame, bg="#ecf0f1", relief=tk.SUNKEN, bd=2)
        result_frame.pack(pady=20, padx=40, fill=tk.BOTH, expand=True)

        tk.Label(result_frame, text="Result:", font=('Arial', 14, 'bold'),
                 bg="#ecf0f1").pack(pady=10)

        self.result_label = tk.Label(result_frame, text="", font=('Arial', 18, 'bold'),
                                     bg="#ecf0f1", fg="#27ae60")
        self.result_label.pack(pady=10)

        # Steps explanation
        self.steps_text = scrolledtext.ScrolledText(result_frame, wrap=tk.WORD,
                                                    font=('Arial', 10), height=8,
                                                    bg="#ffffff")
        self.steps_text.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

    def perform_conversion(self):
        try:
            input_val = self.input_entry.get().strip().upper()
            from_base = self.from_base.get()
            to_base = self.to_base.get()

            if not input_val:
                messagebox.showwarning("Input Required", "Please enter a number to convert!")
                return

            # Convert to decimal first
            if from_base == "Decimal":
                decimal_val = int(input_val)
            elif from_base == "Binary":
                decimal_val = int(input_val, 2)
            elif from_base == "Octal":
                decimal_val = int(input_val, 8)
            elif from_base == "Hexadecimal":
                decimal_val = int(input_val, 16)

            # Convert from decimal to target base
            if to_base == "Decimal":
                result = str(decimal_val)
                steps = f"Direct conversion: {input_val} ({from_base}) = {result} (Decimal)"
            elif to_base == "Binary":
                result = bin(decimal_val)[2:]
                steps = self.explain_decimal_to_binary(decimal_val)
            elif to_base == "Octal":
                result = oct(decimal_val)[2:]
                steps = self.explain_decimal_to_octal(decimal_val)
            elif to_base == "Hexadecimal":
                result = hex(decimal_val)[2:].upper()
                steps = self.explain_decimal_to_hex(decimal_val)

            self.result_label.config(text=result)
            self.steps_text.delete(1.0, tk.END)
            self.steps_text.insert(tk.END, steps)

        except ValueError:
            messagebox.showerror("Invalid Input",
                                 f"Invalid {from_base} number! Please check your input.")

    def explain_decimal_to_binary(self, n):
        steps = f"Converting {n} (Decimal) to Binary:\n\n"
        steps += "Step-by-step division by 2:\n\n"

        original = n
        remainders = []

        while n > 0:
            remainder = n % 2
            remainders.append(str(remainder))
            steps += f"{n} ÷ 2 = {n // 2} remainder {remainder}\n"
            n = n // 2

        remainders.reverse()
        result = ''.join(remainders)

        steps += f"\nReading remainders from bottom to top: {result}\n"
        steps += f"\nVerification:\n"

        for i, bit in enumerate(result):
            pos = len(result) - 1 - i
            steps += f"{bit}×2^{pos} = {int(bit) * (2 ** pos)}\n"

        return steps

    def explain_decimal_to_octal(self, n):
        steps = f"Converting {n} (Decimal) to Octal:\n\n"
        steps += "Step-by-step division by 8:\n\n"

        remainders = []

        while n > 0:
            remainder = n % 8
            remainders.append(str(remainder))
            steps += f"{n} ÷ 8 = {n // 8} remainder {remainder}\n"
            n = n // 8

        remainders.reverse()
        result = ''.join(remainders)

        steps += f"\nReading remainders from bottom to top: {result}\n"

        return steps

    def explain_decimal_to_hex(self, n):
        steps = f"Converting {n} (Decimal) to Hexadecimal:\n\n"
        steps += "Step-by-step division by 16:\n\n"

        hex_digits = "0123456789ABCDEF"
        remainders = []

        while n > 0:
            remainder = n % 16
            hex_digit = hex_digits[remainder]
            remainders.append(hex_digit)
            steps += f"{n} ÷ 16 = {n // 16} remainder {remainder} ({hex_digit})\n"
            n = n // 16

        remainders.reverse()
        result = ''.join(remainders)

        steps += f"\nReading remainders from bottom to top: {result}\n"

        return steps

    def show_practice(self):
        self.clear_content()

        title = ttk.Label(self.content_frame, text="✏️ Practice Questions",
                          style='Title.TLabel')
        title.pack(pady=20)

        # Question type selection
        type_frame = tk.Frame(self.content_frame, bg="#ffffff")
        type_frame.pack(pady=10)

        tk.Label(type_frame, text="Choose Question Type:", font=('Arial', 12, 'bold'),
                 bg="#ffffff").pack(side=tk.LEFT, padx=10)

        self.question_type = ttk.Combobox(type_frame,
                                          values=["All Topics", "Decimal to Binary",
                                                  "Binary to Decimal", "Decimal to Octal",
                                                  "Decimal to Hexadecimal", "Conversions Mixed"],
                                          font=('Arial', 11), state='readonly', width=25)
        self.question_type.set("All Topics")
        self.question_type.pack(side=tk.LEFT, padx=10)

        start_quiz_btn = tk.Button(type_frame, text="Start Quiz",
                                   font=('Arial', 11, 'bold'), bg="#27ae60", fg="white",
                                   relief=tk.FLAT, padx=20, pady=8, cursor="hand2",
                                   command=self.start_quiz)
        start_quiz_btn.pack(side=tk.LEFT, padx=10)

        # Quiz area
        self.quiz_frame = tk.Frame(self.content_frame, bg="#ffffff")
        self.quiz_frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=20)

        welcome_label = tk.Label(self.quiz_frame,
                                 text="Select a question type and click 'Start Quiz' to begin!",
                                 font=('Arial', 14), bg="#ffffff", fg="#7f8c8d")
        welcome_label.pack(pady=100)

    def start_quiz(self):
        for widget in self.quiz_frame.winfo_children():
            widget.destroy()

        self.current_questions = self.generate_questions()
        self.current_question_index = 0
        self.quiz_answers = []

        self.display_question()

    def generate_questions(self):
        questions = []
        question_type = self.question_type.get()

        # Generate 10 random questions
        for _ in range(10):
            if question_type == "All Topics" or question_type == "Conversions Mixed":
                q_type = random.choice(["dec_to_bin", "bin_to_dec", "dec_to_oct",
                                        "dec_to_hex", "concept"])
            elif question_type == "Decimal to Binary":
                q_type = "dec_to_bin"
            elif question_type == "Binary to Decimal":
                q_type = "bin_to_dec"
            elif question_type == "Decimal to Octal":
                q_type = "dec_to_oct"
            elif question_type == "Decimal to Hexadecimal":
                q_type = "dec_to_hex"
            else:
                q_type = "concept"

            questions.append(self.create_question(q_type))

        return questions

    def create_question(self, q_type):
        if q_type == "dec_to_bin":
            num = random.randint(10, 100)
            correct = bin(num)[2:]
            return {
                "question": f"Convert {num} (Decimal) to Binary",
                "answer": correct,
                "type": "input"
            }

        elif q_type == "bin_to_dec":
            num = random.randint(10, 100)
            binary = bin(num)[2:]
            return {
                "question": f"Convert {binary} (Binary) to Decimal",
                "answer": str(num),
                "type": "input"
            }

        elif q_type == "dec_to_oct":
            num = random.randint(10, 100)
            correct = oct(num)[2:]
            return {
                "question": f"Convert {num} (Decimal) to Octal",
                "answer": correct,
                "type": "input"
            }

        elif q_type == "dec_to_hex":
            num = random.randint(10, 255)
            correct = hex(num)[2:].upper()
            return {
                "question": f"Convert {num} (Decimal) to Hexadecimal",
                "answer": correct,
                "type": "input"
            }

        else:  # concept questions
            concepts = [
                {
                    "question": "How many digits does the Binary number system use?",
                    "options": ["2", "8", "10", "16"],
                    "answer": "2"
                },
                {
                    "question": "What is the base of the Hexadecimal number system?",
                    "options": ["2", "8", "10", "16"],
                    "answer": "16"
                },
                {
                    "question": "Which letter represents 15 in Hexadecimal?",
                    "options": ["E", "F", "D", "10"],
                    "answer": "F"
                },
                {
                    "question": "What does 'A' represent in Hexadecimal?",
                    "options": ["10", "11", "12", "15"],
                    "answer": "10"
                },
                {
                    "question": "How many binary digits make up one byte?",
                    "options": ["4", "8", "16", "32"],
                    "answer": "8"
                },
                {
                    "question": "What is the Octal number system base?",
                    "options": ["6", "7", "8", "9"],
                    "answer": "8"
                },
                {
                    "question": "What is 1111 in binary equal to in decimal?",
                    "options": ["12", "13", "14", "15"],
                    "answer": "15"
                },
                {
                    "question": "Which number system uses digits 0-7?",
                    "options": ["Binary", "Octal", "Decimal", "Hexadecimal"],
                    "answer": "Octal"
                }
            ]

            concept = random.choice(concepts)
            concept["type"] = "mcq"
            return concept

    def display_question(self):
        for widget in self.quiz_frame.winfo_children():
            widget.destroy()

        if self.current_question_index >= len(self.current_questions):
            self.show_quiz_results()
            return

        question_data = self.current_questions[self.current_question_index]

        # Progress indicator
        progress_text = f"Question {self.current_question_index + 1} of {len(self.current_questions)}"
        progress_label = tk.Label(self.quiz_frame, text=progress_text,
                                  font=('Arial', 12, 'bold'), bg="#ffffff", fg="#3498db")
        progress_label.pack(pady=10)

        # Question frame
        q_frame = tk.Frame(self.quiz_frame, bg="#ecf0f1", relief=tk.RAISED, bd=2)
        q_frame.pack(fill=tk.BOTH, expand=True, pady=20)

        question_label = tk.Label(q_frame, text=question_data["question"],
                                  font=('Arial', 16, 'bold'), bg="#ecf0f1",
                                  wraplength=600, pady=20)
        question_label.pack()

        self.answer_var = tk.StringVar()

        if question_data["type"] == "input":
            answer_frame = tk.Frame(q_frame, bg="#ecf0f1")
            answer_frame.pack(pady=20)

            tk.Label(answer_frame, text="Your Answer:", font=('Arial', 12),
                     bg="#ecf0f1").pack()

            answer_entry = tk.Entry(answer_frame, textvariable=self.answer_var,
                                    font=('Arial', 14), width=30)
            answer_entry.pack(pady=10)
            answer_entry.focus()
            answer_entry.bind('<Return>', lambda e: self.check_answer())

        else:  # MCQ
            options_frame = tk.Frame(q_frame, bg="#ecf0f1")
            options_frame.pack(pady=20)

            for option in question_data["options"]:
                rb = tk.Radiobutton(options_frame, text=option, variable=self.answer_var,
                                    value=option, font=('Arial', 12), bg="#ecf0f1",
                                    padx=20, pady=10)
                rb.pack(anchor='w')

        # Submit button
        submit_btn = tk.Button(q_frame, text="Submit Answer",
                               font=('Arial', 12, 'bold'), bg="#3498db", fg="white",
                               relief=tk.FLAT, padx=30, pady=10, cursor="hand2",
                               command=self.check_answer)
        submit_btn.pack(pady=20)

    def check_answer(self):
        user_answer = self.answer_var.get().strip().upper()
        question_data = self.current_questions[self.current_question_index]
        correct_answer = question_data["answer"].upper()

        is_correct = user_answer == correct_answer

        self.quiz_answers.append({
            "question": question_data["question"],
            "user_answer": user_answer,
            "correct_answer": correct_answer,
            "is_correct": is_correct
        })

        # Show feedback
        if is_correct:
            self.total_questions += 1
            self.score += 1
            messagebox.showinfo("Correct! ✓",
                                f"Great job! The answer is {correct_answer}")
        else:
            self.total_questions += 1
            messagebox.showerror("Incorrect ✗",
                                 f"Sorry, the correct answer is: {correct_answer}\n\n"
                                 f"Your answer was: {user_answer if user_answer else '(empty)'}")

        self.current_question_index += 1
        self.display_question()

    def show_quiz_results(self):
        for widget in self.quiz_frame.winfo_children():
            widget.destroy()

        score = sum(1 for ans in self.quiz_answers if ans["is_correct"])
        total = len(self.quiz_answers)
        percentage = (score / total * 100) if total > 0 else 0

        # Results header
        tk.Label(self.quiz_frame, text="Quiz Complete! 🎉",
                 font=('Arial', 20, 'bold'), bg="#ffffff", fg="#27ae60").pack(pady=20)

        # Score display
        score_frame = tk.Frame(self.quiz_frame, bg="#ecf0f1", relief=tk.RAISED, bd=2)
        score_frame.pack(pady=20, padx=40, fill=tk.X)

        tk.Label(score_frame, text=f"Your Score: {score} / {total}",
                 font=('Arial', 18, 'bold'), bg="#ecf0f1", fg="#2c3e50").pack(pady=10)

        tk.Label(score_frame, text=f"Percentage: {percentage:.1f}%",
                 font=('Arial', 14), bg="#ecf0f1", fg="#34495e").pack(pady=5)

        # Performance message
        if percentage >= 90:
            msg = "Excellent! You've mastered number systems! 🌟"
            color = "#27ae60"
        elif percentage >= 70:
            msg = "Good job! Keep practicing! 👍"
            color = "#f39c12"
        elif percentage >= 50:
            msg = "Not bad! Review the lessons and try again. 📚"
            color = "#e67e22"
        else:
            msg = "Keep learning! Practice makes perfect. 💪"
            color = "#e74c3c"

        tk.Label(score_frame, text=msg, font=('Arial', 12), bg="#ecf0f1",
                 fg=color, pady=10).pack()

        # Review answers button
        review_btn = tk.Button(self.quiz_frame, text="Review Answers",
                               font=('Arial', 11, 'bold'), bg="#3498db", fg="white",
                               relief=tk.FLAT, padx=20, pady=10, cursor="hand2",
                               command=self.show_answer_review)
        review_btn.pack(pady=10)

        # Retry button
        retry_btn = tk.Button(self.quiz_frame, text="Take Another Quiz",
                              font=('Arial', 11, 'bold'), bg="#27ae60", fg="white",
                              relief=tk.FLAT, padx=20, pady=10, cursor="hand2",
                              command=self.start_quiz)
        retry_btn.pack(pady=10)

    def show_answer_review(self):
        review_window = tk.Toplevel(self.root)
        review_window.title("Answer Review")
        review_window.geometry("700x600")
        review_window.configure(bg="#ffffff")

        tk.Label(review_window, text="Answer Review",
                 font=('Arial', 18, 'bold'), bg="#ffffff").pack(pady=20)

        # Scrollable review
        review_text = scrolledtext.ScrolledText(review_window, wrap=tk.WORD,
                                                font=('Arial', 10), bg="#f8f9fa")
        review_text.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        for i, answer in enumerate(self.quiz_answers, 1):
            status = "✓ CORRECT" if answer["is_correct"] else "✗ INCORRECT"
            color = "green" if answer["is_correct"] else "red"

            review_text.insert(tk.END, f"\nQuestion {i}: {answer['question']}\n", "bold")
            review_text.insert(tk.END, f"Your Answer: {answer['user_answer']}\n")
            review_text.insert(tk.END, f"Correct Answer: {answer['correct_answer']}\n")
            review_text.insert(tk.END, f"Status: {status}\n", color)
            review_text.insert(tk.END, "-" * 70 + "\n")

        review_text.tag_config("bold", font=('Arial', 10, 'bold'))
        review_text.tag_config("green", foreground="#27ae60", font=('Arial', 10, 'bold'))
        review_text.tag_config("red", foreground="#e74c3c", font=('Arial', 10, 'bold'))
        review_text.configure(state='disabled')

        close_btn = tk.Button(review_window, text="Close",
                              font=('Arial', 11, 'bold'), bg="#95a5a6", fg="white",
                              relief=tk.FLAT, padx=20, pady=10, cursor="hand2",
                              command=review_window.destroy)
        close_btn.pack(pady=10)

    def show_progress(self):
        self.clear_content()

        title = ttk.Label(self.content_frame, text="📊 Your Learning Progress",
                          style='Title.TLabel')
        title.pack(pady=20)

        if self.total_questions == 0:
            tk.Label(self.content_frame,
                     text="No quiz data yet. Complete some quizzes to see your progress!",
                     font=('Arial', 14), bg="#ffffff", fg="#7f8c8d").pack(pady=100)
            return

        # Statistics frame
        stats_frame = tk.Frame(self.content_frame, bg="#ffffff")
        stats_frame.pack(pady=20, padx=40, fill=tk.BOTH, expand=True)

        # Overall statistics
        overall_frame = tk.Frame(stats_frame, bg="#ecf0f1", relief=tk.RAISED, bd=2)
        overall_frame.pack(fill=tk.X, pady=10)

        tk.Label(overall_frame, text="Overall Statistics",
                 font=('Arial', 16, 'bold'), bg="#ecf0f1").pack(pady=15)

        accuracy = (self.score / self.total_questions * 100) if self.total_questions > 0 else 0

        stats_data = [
            ("Total Questions Attempted", str(self.total_questions)),
            ("Correct Answers", str(self.score)),
            ("Incorrect Answers", str(self.total_questions - self.score)),
            ("Accuracy Rate", f"{accuracy:.1f}%")
        ]

        for label, value in stats_data:
            row_frame = tk.Frame(overall_frame, bg="#ecf0f1")
            row_frame.pack(fill=tk.X, padx=40, pady=5)

            tk.Label(row_frame, text=label + ":", font=('Arial', 12),
                     bg="#ecf0f1", anchor='w').pack(side=tk.LEFT)

            tk.Label(row_frame, text=value, font=('Arial', 12, 'bold'),
                     bg="#ecf0f1", fg="#2980b9", anchor='e').pack(side=tk.RIGHT)

        # Progress bar
        progress_frame = tk.Frame(stats_frame, bg="#ffffff")
        progress_frame.pack(pady=30)

        tk.Label(progress_frame, text="Accuracy Progress",
                 font=('Arial', 14, 'bold'), bg="#ffffff").pack(pady=10)

        canvas = tk.Canvas(progress_frame, width=400, height=30, bg="#ecf0f1",
                           highlightthickness=0)
        canvas.pack()

        # Draw progress bar
        fill_width = int(400 * (accuracy / 100))
        if accuracy >= 80:
            bar_color = "#27ae60"
        elif accuracy >= 60:
            bar_color = "#f39c12"
        else:
            bar_color = "#e74c3c"

        canvas.create_rectangle(0, 0, fill_width, 30, fill=bar_color, outline="")
        canvas.create_text(200, 15, text=f"{accuracy:.1f}%",
                           font=('Arial', 12, 'bold'), fill="white")

        # Achievements
        achievements_frame = tk.Frame(stats_frame, bg="#ecf0f1", relief=tk.RAISED, bd=2)
        achievements_frame.pack(fill=tk.X, pady=20)

        tk.Label(achievements_frame, text="🏆 Achievements",
                 font=('Arial', 14, 'bold'), bg="#ecf0f1").pack(pady=15)

        achievements = []
        if self.total_questions >= 10:
            achievements.append("🎯 Completed 10+ questions")
        if self.total_questions >= 50:
            achievements.append("⭐ Completed 50+ questions")
        if accuracy >= 80:
            achievements.append("🌟 80%+ Accuracy")
        if accuracy >= 90:
            achievements.append("💎 90%+ Accuracy - Expert Level!")
        if self.score >= 20:
            achievements.append("🔥 20+ Correct Answers Streak")

        if achievements:
            for achievement in achievements:
                tk.Label(achievements_frame, text=achievement,
                         font=('Arial', 11), bg="#ecf0f1", fg="#27ae60",
                         pady=5).pack()
        else:
            tk.Label(achievements_frame, text="Complete more quizzes to unlock achievements!",
                     font=('Arial', 11), bg="#ecf0f1", fg="#7f8c8d",
                     pady=10).pack()

        # Reset progress button
        reset_btn = tk.Button(stats_frame, text="Reset Progress",
                              font=('Arial', 10), bg="#e74c3c", fg="white",
                              relief=tk.FLAT, padx=15, pady=8, cursor="hand2",
                              command=self.reset_progress)
        reset_btn.pack(pady=20)

    def reset_progress(self):
        if messagebox.askyesno("Reset Progress",
                               "Are you sure you want to reset all your progress? This cannot be undone."):
            self.score = 0
            self.total_questions = 0
            messagebox.showinfo("Progress Reset", "Your progress has been reset successfully!")
            self.show_progress()


def main():
    root = tk.Tk()
    app = NumberSystemsLearningApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()