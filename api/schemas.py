from pydantic import BaseModel, Field
from typing import List, Optional, Union, Dict, Any
from datetime import datetime

class Message(BaseModel):
    role: str = Field(..., description="消息角色: user, assistant, system, function")
    content: Union[str, List[Dict[str, Any]]] = Field(..., description="消息内容")
    name: Optional[str] = Field(None, description="可选的名称")
    reasoning: Optional[str] = Field(None, description="可选的推理内容")

class ChatCompletionRequest(BaseModel):
    model: str = Field(..., description="模型名称")
    messages: List[Message] = Field(..., description="对话消息列表")
    stream: Optional[bool] = Field(False, description="是否流式响应")
    temperature: Optional[float] = Field(1.0, ge=0.0, le=2.0, description="随机性控制")
    max_tokens: Optional[int] = Field(None, description="最大生成token数")
    top_p: Optional[float] = Field(1.0, ge=0.0, le=1.0, description="核采样参数")
    frequency_penalty: Optional[float] = Field(0.0, ge=-2.0, le=2.0, description="频率惩罚")
    presence_penalty: Optional[float] = Field(0.0, ge=-2.0, le=2.0, description="存在惩罚")
    stop: Optional[Union[str, List[str]]] = Field(None, description="停止序列")
    user: Optional[str] = Field(None, description="用户标识")

class CompletionRequest(BaseModel):
    model: str = Field(..., description="模型名称")
    prompt: Union[str, List[str]] = Field(..., description="提示文本")
    stream: Optional[bool] = Field(False, description="是否流式响应")
    temperature: Optional[float] = Field(1.0, ge=0.0, le=2.0, description="随机性控制")
    max_tokens: Optional[int] = Field(16, description="最大生成token数")
    top_p: Optional[float] = Field(1.0, ge=0.0, le=1.0, description="核采样参数")
    frequency_penalty: Optional[float] = Field(0.0, ge=-2.0, le=2.0, description="频率惩罚")
    presence_penalty: Optional[float] = Field(0.0, ge=-2.0, le=2.0, description="存在惩罚")
    stop: Optional[Union[str, List[str]]] = Field(None, description="停止序列")
    user: Optional[str] = Field(None, description="用户标识")

class EmbeddingRequest(BaseModel):
    model: str = Field(..., description="模型名称")
    input: Union[str, List[str]] = Field(..., description="输入文本")
    user: Optional[str] = Field(None, description="用户标识")

class Usage(BaseModel):
    prompt_tokens: int = Field(..., description="提示token数")
    completion_tokens: int = Field(..., description="完成token数")
    total_tokens: int = Field(..., description="总token数")

class Choice(BaseModel):
    index: int = Field(..., description="选择索引")
    message: Optional[Message] = Field(None, description="消息")
    text: Optional[str] = Field(None, description="文本")
    finish_reason: Optional[str] = Field(None, description="结束原因")

class ChatCompletionResponse(BaseModel):
    id: str = Field(..., description="响应ID")
    object: str = Field("chat.completion", description="对象类型")
    created: int = Field(..., description="创建时间戳")
    model: str = Field(..., description="模型名称")
    choices: List[Choice] = Field(..., description="选择列表")
    usage: Usage = Field(..., description="Token使用情况")

class CompletionResponse(BaseModel):
    id: str = Field(..., description="响应ID")
    object: str = Field("text_completion", description="对象类型")
    created: int = Field(..., description="创建时间戳")
    model: str = Field(..., description="模型名称")
    choices: List[Choice] = Field(..., description="选择列表")
    usage: Usage = Field(..., description="Token使用情况")

class Embedding(BaseModel):
    index: int = Field(..., description="嵌入索引")
    embedding: List[float] = Field(..., description="嵌入向量")
    object: str = Field("embedding", description="对象类型")

class EmbeddingResponse(BaseModel):
    id: str = Field(..., description="响应ID")
    object: str = Field("list", description="对象类型")
    created: int = Field(..., description="创建时间戳")
    model: str = Field(..., description="模型名称")
    data: List[Embedding] = Field(..., description="嵌入数据")
    usage: Usage = Field(..., description="Token使用情况")

class ModelInfo(BaseModel):
    id: str = Field(..., description="模型ID")
    object: str = Field("model", description="对象类型")
    created: int = Field(..., description="创建时间戳")
    owned_by: str = Field(..., description="所有者")

class ModelListResponse(BaseModel):
    object: str = Field("list", description="对象类型")
    data: List[ModelInfo] = Field(..., description="模型列表")

class ErrorResponse(BaseModel):
    error: Dict[str, Any] = Field(..., description="错误信息")

class UserCreate(BaseModel):
    username: str = Field(..., description="用户名")
    email: str = Field(..., description="邮箱")
    password: str = Field(..., description="密码")

class UserLogin(BaseModel):
    username: str = Field(..., description="用户名")
    password: str = Field(..., description="密码")

class Token(BaseModel):
    access_token: str = Field(..., description="访问令牌")
    token_type: str = Field("bearer", description="令牌类型")

class ApiKeyCreate(BaseModel):
    name: str = Field(..., description="密钥名称")
    quota_limit: Optional[int] = Field(None, description="配额限制")
    expires_at: Optional[datetime] = Field(None, description="过期时间")

class ApiKeyUpdate(BaseModel):
    name: Optional[str] = Field(None, description="密钥名称")
    quota_limit: Optional[int] = Field(None, description="配额限制")
    expires_at: Optional[datetime] = Field(None, description="过期时间")
    is_active: Optional[bool] = Field(None, description="是否激活")

class ApiKeyResponse(BaseModel):
    id: int
    user_id: int
    key: str
    name: str
    quota_limit: Optional[int]
    quota_used: int
    is_active: bool
    expires_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class ChangePasswordRequest(BaseModel):
    current_password: str = Field(..., description="当前密码")
    new_password: str = Field(..., description="新密码")

class UpdateProfileRequest(BaseModel):
    username: Optional[str] = Field(None, description="用户名")
    email: Optional[str] = Field(None, description="邮箱")
    notify_email: Optional[bool] = Field(None, description="邮件通知")
    notify_billing: Optional[bool] = Field(None, description="账单通知")
    notify_announcement: Optional[bool] = Field(None, description="系统公告通知")

class SendCodeRequest(BaseModel):
    email: str = Field(..., description="邮箱地址")
    type: str = Field("register", description="验证码类型: register, login, reset_password, verify_email")

class VerifyCodeRequest(BaseModel):
    email: str = Field(..., description="邮箱地址")
    code: str = Field(..., description="验证码")
    type: str = Field("register", description="验证码类型: register, login, reset_password, verify_email")

class ResetPasswordRequest(BaseModel):
    email: str = Field(..., description="邮箱地址")
    code: str = Field(..., description="验证码")
    new_password: str = Field(..., description="新密码")
