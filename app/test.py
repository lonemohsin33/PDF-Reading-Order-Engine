import requests
from bs4 import BeautifulSoup

def decode_secret_message(url):
  html = requests.get(url).text
  soup = BeautifulSoup(html, "html.parser")

  rows = soup.find_all("tr")
  points = []

  for row in rows[1:]:
    cells = row.find_all(["td", "th"])
    if len(cells)>=3:
      x = int(cells[0].get_text(strip=True))
      char = cells[1].get_text(strip=True)
      y = int(cells[2].get_text(strip=True))
      points.append((x,y,char))
  if not points:
    raise ValueError("No coordinate data found")
  max_x = max(x for x,y,char in points)
  max_y = max(y for x,y, char in points)

  grid = [[" "]* (max_x+1) for _ in range(max_y +1)]
  for x,y,char in points:
    grid[y][x] = char

  for row in grid:
    print("".join(row))
decode_secret_message("https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub")