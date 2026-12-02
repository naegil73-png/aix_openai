from urllib.parse import urlparse
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent
print(LAB_DIR)

# cleaned_url = 'http://www.naver.com/i.jpg?id=aaa&pw=1111'
# parsed = urlparse(cleaned_url)