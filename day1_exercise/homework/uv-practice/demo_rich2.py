from rich.console import Console
from rich.table import Table
from rich import box
from datetime import date

console = Console()

# ข้อมูลหน่วย: (ชื่อหน่วย, กำลังพลพร้อม, กำลังพลทั้งหมด)
units = [
    ("ร้อย.1 พัน.1",  87, 100),
    ("ร้อย.2 พัน.1",  72, 100),
    ("ร้อย.3 พัน.1",  95, 100),
]

def readiness_bar(percent):
    filled = int(percent / 10)
    bar = "█" * filled + "░" * (10 - filled)
    return bar

def readiness_color(percent):
    if percent >= 90:
        return "green"
    elif percent >= 70:
        return "yellow"
    else:
        return "red"

# สร้างตาราง
table = Table(
    title=f"[bold cyan]รายงานความพร้อมหน่วย[/bold cyan]\n[dim]วันที่ {date.today().strftime('%d/%m/%Y')}[/dim]",
    box=box.DOUBLE_EDGE,
    show_header=True,
    header_style="bold white on dark_blue",
    title_justify="center",
)

table.add_column("ลำดับ",       justify="center", style="dim",        width=8)
table.add_column("ชื่อหน่วย",   justify="left",   style="bold",       width=18)
table.add_column("พร้อม/ทั้งหมด", justify="center",                   width=16)
table.add_column("ค่าความพร้อม", justify="center",                    width=14)
table.add_column("แถบสถานะ",    justify="left",                       width=18)

for i, (name, ready, total) in enumerate(units, start=1):
    percent = round(ready / total * 100)
    color   = readiness_color(percent)
    bar     = readiness_bar(percent)

    table.add_row(
        str(i),
        name,
        f"{ready}/{total}",
        f"[{color}]{percent}%[/{color}]",
        f"[{color}]{bar}[/{color}]",
    )

console.print()
console.print(table)
console.print()

# สรุปภาพรวม
avg = round(sum(r / t * 100 for _, r, t in units) / len(units))
color = readiness_color(avg)
console.print(f"  [bold]ค่าความพร้อมเฉลี่ยรวม:[/bold] [{color}]{avg}%[/{color}]  {readiness_bar(avg)}")
console.print()