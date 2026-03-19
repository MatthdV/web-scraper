#!/usr/bin/env python3
"""
Web Scraper - Advanced scraping with JavaScript rendering
"""

import argparse
import json
import asyncio
from playwright.async_api import async_playwright
from typing import List, Optional, Dict

async def scrape_url(
    url: str,
    render_js: bool = True,
    cookies: Optional[str] = None,
    wait_for: Optional[str] = None,
    selectors: Optional[List[str]] = None,
    screenshot: Optional[str] = None,
    timeout: int = 30000
) -> Dict:
    """
    Scrape a URL with optional JavaScript rendering
    
    Args:
        url: URL to scrape
        render_js: Whether to render JavaScript
        cookies: Cookie string (format: "name=value;name2=value2")
        wait_for: CSS selector to wait for
        selectors: List of CSS selectors to extract
        screenshot: Path to save screenshot
        timeout: Page load timeout in ms
    
    Returns:
        Dict with extracted data
    """
    result = {
        'url': url,
        'title': '',
        'content': {},
        'screenshot': None,
        'success': False,
        'error': None
    }
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        )
        
        # Set cookies if provided
        if cookies:
            cookie_list = []
            for cookie in cookies.split(';'):
                if '=' in cookie:
                    name, value = cookie.strip().split('=', 1)
                    cookie_list.append({
                        'name': name,
                        'value': value,
                        'domain': '.' + url.split('/')[2].replace('www.', ''),
                        'path': '/'
                    })
            await context.add_cookies(cookie_list)
        
        page = await context.new_page()
        
        try:
            # Navigate to URL
            await page.goto(url, wait_until='networkidle', timeout=timeout)
            
            # Wait for specific element if requested
            if wait_for:
                await page.wait_for_selector(wait_for, timeout=10000)
            
            # Get title
            result['title'] = await page.title()
            
            # Extract content by selectors
            if selectors:
                for selector in selectors:
                    elements = await page.query_selector_all(selector)
                    texts = []
                    for el in elements:
                        text = await el.text_content()
                        if text:
                            texts.append(text.strip())
                    result['content'][selector] = texts
            else:
                # Get full text content
                body = await page.query_selector('body')
                if body:
                    result['content']['full_text'] = await body.text_content()
            
            # Take screenshot if requested
            if screenshot:
                await page.screenshot(path=screenshot, full_page=True)
                result['screenshot'] = screenshot
            
            result['success'] = True
            
        except Exception as e:
            result['error'] = str(e)
            print(f"Error scraping {url}: {e}")
        
        finally:
            await browser.close()
    
    return result

def main():
    parser = argparse.ArgumentParser(description='Advanced Web Scraper')
    parser.add_argument('url', help='URL to scrape')
    parser.add_argument('--render-js', action='store_true', default=True,
                       help='Render JavaScript (default: True)')
    parser.add_argument('--cookies', help='Cookies string (name=value;name2=value2)')
    parser.add_argument('--wait-for', help='CSS selector to wait for')
    parser.add_argument('--extract', help='Comma-separated CSS selectors')
    parser.add_argument('--screenshot', help='Save screenshot to path')
    parser.add_argument('--output', help='Output JSON file')
    parser.add_argument('--timeout', type=int, default=30000,
                       help='Timeout in milliseconds')
    
    args = parser.parse_args()
    
    selectors = args.extract.split(',') if args.extract else None
    
    result = asyncio.run(scrape_url(
        url=args.url,
        render_js=args.render_js,
        cookies=args.cookies,
        wait_for=args.wait_for,
        selectors=selectors,
        screenshot=args.screenshot,
        timeout=args.timeout
    ))
    
    # Output result
    json_output = json.dumps(result, indent=2, ensure_ascii=False)
    
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(json_output)
        print(f"Result saved to {args.output}")
    else:
        print(json_output)

if __name__ == '__main__':
    main()
