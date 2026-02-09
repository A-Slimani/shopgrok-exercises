import re

html = """
<div>
    <span class="actionBar__text"> Showing 18 of 101 products. </span>
</div>
"""

pattern = r"of (\d+)"

match = re.search(pattern, html)
total_no = int(match.group(1)) if match else None
print(total_no)
