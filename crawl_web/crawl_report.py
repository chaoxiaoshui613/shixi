import requests
from bs4 import BeautifulSoup
import html2text
import os
import re
import time
from urllib.parse import urljoin, urlparse

# ==================== 获取脚本所在目录 ====================
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

BASE_URL = "https://hui365.org/workspace/reports/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}
DELAY = 1  # 请求间隔（秒）
MAX_PAGE_INDEX = 20  # 递增探测的最大页数（当首页未发现分页链接时使用）

def fetch_html(url):
    """获取页面 HTML，返回 (状态码, 文本)"""
    try:
        resp = requests.get(url, headers=HEADERS, timeout=10)
        resp.encoding = "utf-8"
        return resp.status_code, resp.text
    except Exception as e:
        print(f"请求失败 {url}: {e}")
        return None, None

def discover_pages(home_html):
    """
    从首页 HTML 中自动发现分页链接。
    策略：
      1. 提取所有 <a> 标签，筛选出位于 /workspace/reports/ 目录下的链接。
      2. 识别文件名符合分页模式（如 index数字.html, page数字.html, p数字.html, 纯数字.html）的 URL。
      3. 如果没找到，回退到递增探测（index1.html, index2.html ...）。
    """
    pages = set()
    soup = BeautifulSoup(home_html, "html.parser")
    
    for a in soup.find_all("a", href=True):
        href = a['href']
        full = urljoin(BASE_URL, href)
        # 必须属于同一域名且在 reports 目录下
        if "hui365.org" not in full or "/workspace/reports/" not in full:
            continue
        # 排除首页本身
        if full == BASE_URL or full == BASE_URL.rstrip('/') + '/':
            continue
        
        filename = full.split('/')[-1]
        # 匹配常见分页命名：index数字.html, page数字.html, p数字.html, 纯数字.html
        if re.search(r'(index|page|p)?\d+\.html$', filename, re.IGNORECASE):
            pages.add(full)
    
    if pages:
        print(f"从首页发现分页链接：{len(pages)} 个")
        return list(pages)
    
    # 回退：递增探测
    print("未从首页发现分页链接，尝试递增探测（index1.html, index2.html ...）")
    for i in range(1, MAX_PAGE_INDEX + 1):
        page_url = urljoin(BASE_URL, f"index{i}.html")
        status, _ = fetch_html(page_url)
        if status == 200:
            pages.add(page_url)
        else:
            # 如果第一个就不存在，可能没有分页
            if i == 1:
                print("没有找到任何分页")
                break
            else:
                # 如果某个不存在，通常后面也没有了（除非跳号）
                break
    return list(pages)

def extract_article_links_from_page(html, page_url):
    """从单个页面提取所有文章详情页链接（.html 结尾，且非分页索引）"""
    soup = BeautifulSoup(html, "html.parser")
    links = set()
    
    for a in soup.find_all("a", href=True):
        href = a.get("href")
        if not href:
            continue
        if href in ["", "#", "javascript:void(0)"]:
            continue
        
        full_url = urljoin(page_url, href)
        parsed = urlparse(full_url)
        if "hui365.org" not in parsed.netloc:
            continue
        
        # 排除分页索引文件自身（所有 index/page/p + 数字 .html）
        filename = full_url.split('/')[-1]
        if re.search(r'(index|page|p)?\d+\.html$', filename, re.IGNORECASE):
            continue
        if full_url == BASE_URL or full_url == BASE_URL.rstrip("/") + "/":
            continue
        
        # 保留所有 .html 结尾的链接（文章详情页）
        if full_url.endswith(".html"):
            links.add(full_url)
    
    return list(links)

def parse_article_detail(html):
    """解析文章详情页，返回标题、日期、正文（HTML）"""
    soup = BeautifulSoup(html, "html.parser")
    
    title = None
    for selector in ["h1", "h2.article-title", ".title", "header h1"]:
        tag = soup.select_one(selector)
        if tag:
            title = tag.get_text(strip=True)
            break
    if not title:
        title = "无标题"
    
    date = None
    for selector in [".date", ".time", ".publish-time", "meta[name='pubdate']", "time"]:
        tag = soup.select_one(selector)
        if tag:
            if tag.name == "meta":
                date = tag.get("content")
            else:
                date = tag.get_text(strip=True)
            break
    if not date:
        date = ""
    
    content = None
    for selector in [".article-content", ".content", ".detail-content", "#content", ".post-content", "article"]:
        tag = soup.select_one(selector)
        if tag:
            content = tag
            break
    if not content:
        body = soup.find("body")
        if body:
            for unwanted in body.select("header, footer, nav, .sidebar, .related"):
                unwanted.decompose()
            content = body
        else:
            content = soup
    
    content_html = str(content) if content else ""
    return title, date, content_html

def save_as_markdown(title, date, content_html, output_dir=None):
    if output_dir is None:
        output_dir = os.path.join(SCRIPT_DIR, "reports_md")
    os.makedirs(output_dir, exist_ok=True)
    
    h = html2text.HTML2Text()
    h.body_width = 0
    h.ignore_links = False
    h.ignore_images = False
    md_content = h.handle(content_html)
    
    full_md = f"# {title}\n\n"
    if date:
        full_md += f"**发布时间：** {date}\n\n---\n\n"
    full_md += md_content
    
    safe_title = re.sub(r'[\\/*?:"<>|]', "", title).strip()
    if not safe_title:
        safe_title = "无标题"
    filename = f"{safe_title}.md"
    if len(filename) > 200:
        filename = filename[:200] + ".md"
    filepath = os.path.join(output_dir, filename)
    
    if os.path.exists(filepath):
        base, ext = os.path.splitext(filename)
        i = 1
        while True:
            new_name = f"{base}_{i}{ext}"
            new_path = os.path.join(output_dir, new_name)
            if not os.path.exists(new_path):
                filepath = new_path
                break
            i += 1
    
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(full_md)
    print(f"已保存：{filepath}")
    return filepath

def main():
    all_links = set()
    
    # 1. 抓取首页
    print("正在抓取首页...")
    status, home_html = fetch_html(BASE_URL)
    if status != 200 or not home_html:
        print("首页抓取失败，退出")
        return
    
    # 从首页提取文章链接（可能包含一些直接列出的文章）
    home_links = extract_article_links_from_page(home_html, BASE_URL)
    print(f"从首页提取到 {len(home_links)} 个文章链接")
    all_links.update(home_links)
    
    # 2. 自动发现分页
    print("\n自动探测分页...")
    pages = discover_pages(home_html)
    if pages:
        print(f"共发现 {len(pages)} 个分页：")
        for p in pages:
            print(f"  {p}")
    else:
        print("未发现任何分页，仅抓取首页内容。")
    
    # 3. 遍历所有分页提取文章链接
    for page_url in pages:
        print(f"正在解析分页：{page_url}")
        status, html = fetch_html(page_url)
        if status != 200 or not html:
            continue
        links = extract_article_links_from_page(html, page_url)
        print(f"  找到 {len(links)} 个链接")
        all_links.update(links)
    
    print(f"\n总计找到 {len(all_links)} 个文章链接（去重后）")
    if not all_links:
        print("未找到任何文章链接，退出")
        return
    
    # 4. 抓取每篇文章的详情
    for idx, link in enumerate(list(all_links), 1):
        print(f"\n[{idx}/{len(all_links)}] 正在抓取：{link}")
        status, detail_html = fetch_html(link)
        if status != 200 or not detail_html:
            print(f"  抓取失败，跳过")
            continue
        
        title, date, content_html = parse_article_detail(detail_html)
        print(f"标题：{title}")
        save_as_markdown(title, date, content_html)
        
        time.sleep(DELAY)
    
    print("\n所有文章抓取完成！")

if __name__ == "__main__":
    main()