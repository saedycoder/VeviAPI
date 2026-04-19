import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Optional, Dict
from sqlalchemy.orm import Session
from database import Setting
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def send_email(to_email: str, subject: str, body: str, settings: Dict[str, str]):
    """独立的发送邮件函数"""
    smtp_host = settings.get('smtp_host', '')
    smtp_port = int(settings.get('smtp_port', '587'))
    smtp_username = settings.get('smtp_username', '')
    smtp_password = settings.get('smtp_password', '')
    from_email = settings.get('smtp_from_email', '')
    from_name = settings.get('smtp_from_name', 'VeviFlow')
    use_tls = settings.get('smtp_use_tls', 'true').lower() == 'true'
    
    logger.info(f"尝试发送邮件到: {to_email}")
    logger.info(f"SMTP配置: {smtp_host}:{smtp_port}, TLS={use_tls}")
    
    if not smtp_host or not smtp_username or not smtp_password or not from_email:
        raise Exception("SMTP not configured")
    
    try:
        msg = MIMEMultipart('alternative')
        msg['From'] = f"{from_name} <{from_email}>"
        msg['To'] = to_email
        msg['Subject'] = subject
        
        # 添加纯文本部分
        part1 = MIMEText(body, 'plain', 'utf-8')
        msg.attach(part1)
        
        # 添加HTML部分（将简单文本转换为HTML）
        html_body = body.replace('\n', '<br>')
        part2 = MIMEText(html_body, 'html', 'utf-8')
        msg.attach(part2)
        
        server = None
        try:
            # 根据端口和TLS设置选择连接方式
            if smtp_port == 465:
                # SSL连接
                logger.info("使用SSL连接")
                context = ssl.create_default_context()
                server = smtplib.SMTP_SSL(smtp_host, smtp_port, context=context, timeout=30)
            else:
                # 普通连接
                logger.info("使用普通连接")
                server = smtplib.SMTP(smtp_host, smtp_port, timeout=30)
                server.set_debuglevel(1)  # 启用调试输出
                
                if use_tls:
                    logger.info("启动TLS加密")
                    server.starttls()
            
            logger.info("正在登录SMTP服务器...")
            server.login(smtp_username, smtp_password)
            logger.info("登录成功")
            
            logger.info("正在发送邮件...")
            server.sendmail(from_email, to_email, msg.as_string())
            logger.info("邮件发送成功")
            
            return True
        finally:
            if server:
                try:
                    server.quit()
                    logger.info("SMTP连接已关闭")
                except:
                    pass
        
    except Exception as e:
        logger.error(f"发送邮件失败: {str(e)}", exc_info=True)
        raise Exception(f"Failed to send email: {str(e)}")

class EmailService:
    def __init__(self, db: Session):
        self.db = db
        self.load_settings()
    
    def load_settings(self):
        """从数据库加载SMTP设置"""
        settings = self.db.query(Setting).filter(Setting.category == 'email').all()
        self.smtp_host = self._get_setting(settings, 'smtp_host', '')
        self.smtp_port = int(self._get_setting(settings, 'smtp_port', '587'))
        self.smtp_username = self._get_setting(settings, 'smtp_username', '')
        self.smtp_password = self._get_setting(settings, 'smtp_password', '')
        self.from_email = self._get_setting(settings, 'smtp_from_email', '')
        self.from_name = self._get_setting(settings, 'smtp_from_name', 'VeviFlow')
        self.use_tls = self._get_setting(settings, 'smtp_use_tls', 'true').lower() == 'true'
    
    def _get_setting(self, settings: list, key: str, default: str) -> str:
        """获取设置值"""
        for setting in settings:
            if setting.key == key:
                return setting.value
        return default
    
    def is_configured(self) -> bool:
        """检查SMTP是否已配置"""
        return bool(self.smtp_host and self.smtp_username and self.smtp_password and self.from_email)
    
    def send_email(
        self,
        to_email: str,
        subject: str,
        html_content: str,
        text_content: Optional[str] = None
    ) -> bool:
        """发送邮件"""
        if not self.is_configured():
            raise Exception("SMTP not configured")
        
        try:
            msg = MIMEMultipart('alternative')
            msg['From'] = f"{self.from_name} <{self.from_email}>"
            msg['To'] = to_email
            msg['Subject'] = subject
            
            if text_content:
                part1 = MIMEText(text_content, 'plain', 'utf-8')
                msg.attach(part1)
            
            part2 = MIMEText(html_content, 'html', 'utf-8')
            msg.attach(part2)
            
            with smtplib.SMTP(self.smtp_host, self.smtp_port) as server:
                if self.use_tls:
                    server.starttls()
                server.login(self.smtp_username, self.smtp_password)
                server.sendmail(self.from_email, to_email, msg.as_string())
            
            return True
        except Exception as e:
            raise Exception(f"Failed to send email: {str(e)}")
    
    def send_verification_code(self, to_email: str, code: str) -> bool:
        """发送邮箱验证码"""
        subject = "VeviFlow 邮箱验证"
        html_content = f"""
        <html>
            <body style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto; padding: 20px;">
                <div style="background: #3b82f6; color: white; padding: 20px; text-align: center; border-radius: 8px;">
                    <h2 style="margin: 0;">VeviFlow 邮箱验证</h2>
                </div>
                <div style="padding: 20px; background: #f9fafb; border-radius: 0 0 8px 8px;">
                    <p>您好，</p>
                    <p>您的邮箱验证码是：</p>
                    <div style="background: #ffffff; border: 2px dashed #3b82f6; padding: 20px; text-align: center; margin: 20px 0; border-radius: 8px;">
                        <span style="font-size: 32px; font-weight: bold; color: #3b82f6; letter-spacing: 8px;">{code}</span>
                    </div>
                    <p>验证码有效期为 5 分钟，请尽快完成验证。</p>
                    <p style="color: #6b7280; font-size: 14px;">如果您没有进行此操作，请忽略此邮件。</p>
                </div>
            </body>
        </html>
        """
        return self.send_email(to_email, subject, html_content)
    
    def send_register_verification(self, to_email: str, code: str) -> bool:
        """发送注册验证码"""
        subject = "VeviFlow 注册验证"
        html_content = f"""
        <html>
            <body style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto; padding: 20px;">
                <div style="background: #10b981; color: white; padding: 20px; text-align: center; border-radius: 8px;">
                    <h2 style="margin: 0;">欢迎注册 VeviFlow</h2>
                </div>
                <div style="padding: 20px; background: #f9fafb; border-radius: 0 0 8px 8px;">
                    <p>您好，</p>
                    <p>感谢您注册 VeviFlow！您的注册验证码是：</p>
                    <div style="background: #ffffff; border: 2px dashed #10b981; padding: 20px; text-align: center; margin: 20px 0; border-radius: 8px;">
                        <span style="font-size: 32px; font-weight: bold; color: #10b981; letter-spacing: 8px;">{code}</span>
                    </div>
                    <p>验证码有效期为 5 分钟，请尽快完成注册。</p>
                    <p style="color: #6b7280; font-size: 14px;">如果您没有进行此操作，请忽略此邮件。</p>
                </div>
            </body>
        </html>
        """
        return self.send_email(to_email, subject, html_content)
    
    def send_password_reset(self, to_email: str, reset_link: str) -> bool:
        """发送密码重置链接"""
        subject = "VeviFlow 密码重置"
        html_content = f"""
        <html>
            <body style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto; padding: 20px;">
                <div style="background: #f59e0b; color: white; padding: 20px; text-align: center; border-radius: 8px;">
                    <h2 style="margin: 0;">VeviFlow 密码重置</h2>
                </div>
                <div style="padding: 20px; background: #f9fafb; border-radius: 0 0 8px 8px;">
                    <p>您好，</p>
                    <p>我们收到了您的密码重置请求。请点击下面的链接重置您的密码：</p>
                    <div style="text-align: center; margin: 30px 0;">
                        <a href="{reset_link}" style="background: #f59e0b; color: white; padding: 12px 30px; text-decoration: none; border-radius: 8px; font-weight: bold; display: inline-block;">
                            重置密码
                        </a>
                    </div>
                    <p style="color: #6b7280;">如果按钮无法点击，请复制以下链接到浏览器：</p>
                    <p style="background: #e5e7eb; padding: 10px; border-radius: 4px; word-break: break-all; font-size: 12px;">{reset_link}</p>
                    <p>链接有效期为 1 小时，请尽快完成重置。</p>
                    <p style="color: #6b7280; font-size: 14px;">如果您没有请求重置密码，请忽略此邮件，您的密码不会被更改。</p>
                </div>
            </body>
        </html>
        """
        return self.send_email(to_email, subject, html_content)
    
    def test_connection(self) -> bool:
        """测试SMTP连接"""
        if not self.is_configured():
            raise Exception("SMTP settings are incomplete")
        
        try:
            with smtplib.SMTP(self.smtp_host, self.smtp_port) as server:
                if self.use_tls:
                    server.starttls()
                server.login(self.smtp_username, self.smtp_password)
            return True
        except Exception as e:
            raise Exception(f"SMTP connection test failed: {str(e)}")
