import math
from tqdm import tqdm
from email.header import Header
from email.mime.text import MIMEText
from email.utils import parseaddr, formataddr
import smtplib
import datetime
import time
from loguru import logger

def get_remind_html():
    remind_template = """
    <!DOCTYPE html>
    <html>
    <head>
    <style>
    body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; line-height: 1.6; color: #333; margin: 0; padding: 0; background-color: #f4f4f4; }
    .container { max-width: 600px; margin: 20px auto; padding: 20px; background-color: #fff; border-radius: 8px; box-shadow: 0 4px 8px rgba(0,0,0,0.05); }
    h1 { color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px; }
    h2 { color: #34495e; margin-top: 20px; }
    ul { list-style-type: none; padding: 0; }
    li { margin-bottom: 15px; padding-left: 20px; position: relative; }
    li:before { content: '✓'; position: absolute; left: 0; color: #27ae60; font-weight: bold; }
    .footer { margin-top: 30px; text-align: center; color: #7f8c8d; font-size: 12px; }
    .highlight { color: #e74c3c; font-weight: bold; }
    </style>
    </head>
    <body>
    <div class="container">
    <h1>Hey，又到月底啦！快来给自己一个月的总结和规划吧。</h1>
    <p>这封邮件是你的专属提醒，帮助你暂停一下，思考这个月过得怎么样，并为下个月做好准备。别急，花15分钟就好。</p>

    <h2>回顾本月：有哪些值得庆祝的小成就？</h2>
    <ul>
        <li><span class="highlight">职业与成长：</span> 检查你的工作目标，这个月有没有完成什么重要的项目？学到了什么新技能？</li>
        <li><span class="highlight">个人生活：</span> 有没有抽出时间陪伴家人朋友？有没有好好休息，完成了哪些想读的书或想看的电影？</li>
        <li><span class="highlight">财务状况：</span> 检查一下你的支出，看看有没有超出预算的地方。记账可以让你更清楚地了解自己的金钱流向。</li>
    </ul>

    <h2>展望下月：你希望达成什么？</h2>
    <ul>
        <li><span class="highlight">设定一个关键目标：</span> 无论是工作上的一个挑战，还是生活中的一个新习惯，给自己设定一个明确、可行的目标。</li>
        <li><span class="highlight">学习计划：</span> 想要学习某个新工具，或者读完某本书？现在就把它列入下月的计划中吧。</li>
        <li><span class="highlight">健康与幸福：</span> 提醒自己保持运动，保证充足睡眠。可以计划一次短途旅行，或者尝试一个新爱好。</li>
    </ul>

    <p>记住，不必做到完美，只要比昨天进步一点点就好。持续的自我反思，是个人成长的加速器。</p>

    <div class="footer">
        这是你为自己设定的每月提醒，别忘了回复给自己，记录下你的总结和计划哦！
    </div>
    </div>
    </body>
    </html>
    """
    return remind_template

def get_empty_html():
  block_template = """
  <table border="0" cellpadding="0" cellspacing="0" width="100%" style="font-family: Arial, sans-serif; border: 1px solid #ddd; border-radius: 8px; padding: 16px; background-color: #f9f9f9;">
  <tr>
    <td style="font-size: 20px; font-weight: bold; color: #333;">
        No Papers Today. Take a Rest!
    </td>
  </tr>
  </table>
  """
  return block_template

def get_block_html(title:str, authors:str, rate:str,arxiv_id:str, abstract:str, pdf_url:str, code_url:str=None, affiliations:str=None):
    code = f'<a href="{code_url}" style="display: inline-block; text-decoration: none; font-size: 14px; font-weight: bold; color: #fff; background-color: #5bc0de; padding: 8px 16px; border-radius: 4px; margin-left: 8px;">Code</a>' if code_url else ''
    block_template = """
    <table border="0" cellpadding="0" cellspacing="0" width="100%" style="font-family: Arial, sans-serif; border: 1px solid #ddd; border-radius: 8px; padding: 16px; background-color: #f9f9f9;">
    <tr>
        <td style="font-size: 20px; font-weight: bold; color: #333;">
            {title}
        </td>
    </tr>
    <tr>
        <td style="font-size: 14px; color: #666; padding: 8px 0;">
            {authors}
            <br>
            <i>{affiliations}</i>
        </td>
    </tr>
    <tr>
        <td style="font-size: 14px; color: #333; padding: 8px 0;">
            <strong>Relevance:</strong> {rate}
        </td>
    </tr>
    <tr>
        <td style="font-size: 14px; color: #333; padding: 8px 0;">
            <strong>arXiv ID:</strong> {arxiv_id}
        </td>
    </tr>
    <tr>
        <td style="font-size: 14px; color: #333; padding: 8px 0;">
            <strong>TLDR:</strong> {abstract}
        </td>
    </tr>

    <tr>
        <td style="padding: 8px 0;">
            <a href="{pdf_url}" style="display: inline-block; text-decoration: none; font-size: 14px; font-weight: bold; color: #fff; background-color: #d9534f; padding: 8px 16px; border-radius: 4px;">PDF</a>
            {code}
        </td>
    </tr>
</table>
"""
    return block_template.format(title=title, authors=authors,rate=rate,arxiv_id=arxiv_id, abstract=abstract, pdf_url=pdf_url, code=code, affiliations=affiliations)

def get_stars(score:float):
    full_star = '<span class="full-star">⭐</span>'
    half_star = '<span class="half-star">⭐</span>'
    low = 6
    high = 8
    if score <= low:
        return ''
    elif score >= high:
        return full_star * 5
    else:
        interval = (high-low) / 10
        star_num = math.ceil((score-low) / interval)
        full_star_num = int(star_num/2)
        half_star_num = star_num - full_star_num * 2
        return '<div class="star-wrapper">'+full_star * full_star_num + half_star * half_star_num + '</div>'
    
def send_email(sender:str, receiver:str, password:str,smtp_server:str,smtp_port:int, html:str,):
    def _format_addr(s):
        name, addr = parseaddr(s)
        return formataddr((Header(name, 'utf-8').encode(), addr))

    msg = MIMEText(html, 'html', 'utf-8')
    msg['From'] = _format_addr('Sweety Reminder <%s>' % sender)
    msg['To'] = _format_addr('You <%s>' % receiver)
    today = datetime.datetime.now().strftime('%Y/%m/%d')
    msg['Subject'] = Header(f'Reminder {today}', 'utf-8').encode()

    try:
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
    except Exception as e:
        logger.warning(f"Failed to use TLS. {e}")
        logger.warning(f"Try to use SSL.")
        server = smtplib.SMTP_SSL(smtp_server, smtp_port)

    server.login(sender, password)
    server.sendmail(sender, [receiver], msg.as_string())
    server.quit()
    logger.info(f"Email sent successfully! If you don't receive the email, please check the configuration and the junk box.")
