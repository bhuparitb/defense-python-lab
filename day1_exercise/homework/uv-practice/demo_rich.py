from rich.table import Table
from rich.console import Console

console = Console()
table = Table(title="ความพร้อมหน่วย")
table.add_column("หน่วยงาน", style="cyan")
table.add_column("ความพร้อม", justify="right", style="green")

# set the data for the table
# ("กองพัน A", "95")
for name, score in [("กองพัน A", "95"), ("กองพัน B", "75"), ("ศูนย์ไซเบอร์", "88")]:
    table.add_row(name, score)

console.print(table)