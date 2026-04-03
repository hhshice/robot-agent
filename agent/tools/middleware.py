from utils.prompt_loader import load_system_prompts, load_report_prompts
from utils.logger_handler import logger


class MiddlewareContext:
    _context = {"report": False}

    @classmethod
    def set_report(cls, value: bool):
        cls._context["report"] = value

    @classmethod
    def get_report(cls) -> bool:
        return cls._context.get("report", False)

    @classmethod
    def reset(cls):
        cls._context = {"report": False}


def get_dynamic_prompt():
    if MiddlewareContext.get_report():
        return load_report_prompts()
    return load_system_prompts()


def log_tool_call(tool_name: str, args: dict):
    logger.info(f"[tool monitor]执行工具：{tool_name}")
    logger.info(f"[tool monitor]传入参数：{args}")


def log_tool_result(tool_name: str, success: bool, error: str = None):
    if success:
        logger.info(f"[tool monitor]工具{tool_name}调用成功")
    else:
        logger.error(f"工具{tool_name}调用失败，原因：{error}")


def log_model_call(message_count: int, last_message_type: str, last_message_content: str):
    logger.info(f"[log_before_model]即将调用模型，带有{message_count}条消息。")
    logger.debug(f"[log_before_model]{last_message_type} | {last_message_content}")
