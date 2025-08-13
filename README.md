# self-mailer
A tool for sending emails to yourself for verification or reminders.

![效果展示](./assets/basic.png)

## 开发规划
- [x] 每月发一封固定格式的email
- [ ] 使用LLM发email
- [ ] 增添email的样式

## 环境变量

| Key | Required | Type |Description | Example |
| :--- | :---: | :---  | :---  | :--- |
| SMTP_SERVER | ✅ | str | The SMTP server that sends the email. I recommend to utilize a seldom-used email for this. Ask your email provider (Gmail, QQ, Outlook, ...) for its SMTP server| smtp.qq.com |
| SMTP_PORT | ✅ | int | The port of SMTP server. | 465或者587 |
| SENDER | ✅ | str | The email account of the SMTP server that sends you email. | abc@qq.com |
| SENDER_PASSWORD | ✅ | str | The password of the sender account. Note that it's not necessarily the password for logging in the e-mail client, but the authentication code for SMTP service. Ask your email provider for this.   | abcdefghijklmn |
| RECEIVER | ✅ | str | The e-mail address that receives the paper list. | abc@outlook.com |

在这里设置仓库的私有环境变量：
![repository secrets](./assets/repository_secrets.png)

[qq邮箱SMTP/IMTP服务](https://wx.mail.qq.com/list/readtemplate?name=app_intro.html#/agreement/authorizationCode): 在设置中找到授权码，授权码是QQ邮箱用于登录第三方客户端/服务的专用密码，适用于登录以下服务：POP3/IMAP/SMTP/Exchange/CardDAV/CalDAV 服务

## github workflow
[github workflow](https://docs.github.com/en/actions/how-tos/write-workflows)

## ❤️ Acknowledgement
- [zotero-arxiv-daily](https://github.com/TideDra/zotero-arxiv-daily)