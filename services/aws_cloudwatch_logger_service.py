from configs.aws_db_config import AWS_LOG_GROUP,AWS_LOG_STREAM 
import logging
import watchtower



class CloudWatchLogger:
    def __init__(self, aws_group_name: str = AWS_LOG_GROUP, aws_stream_name: str=AWS_LOG_STREAM, logger_name: str = "m_vikash_automation"):
        self.logger = logging.getLogger(logger_name)
        self.logger.setLevel(logging.INFO)

        formatter = logging.Formatter(
            "%(asctime)s [%(levelname)s] %(filename)s:%(lineno)d - %(message)s"
        )
 
        if not any(isinstance(h, watchtower.CloudWatchLogHandler) for h in self.logger.handlers):
            cloudwatch_handler = watchtower.CloudWatchLogHandler(
                log_group=aws_group_name,
                stream_name=aws_stream_name,
            )
            cloudwatch_handler.setFormatter(formatter)
            self.logger.addHandler(cloudwatch_handler)

 
