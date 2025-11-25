from abc import ABC,abstractmethod
from jinja2 import Template
from typing import Union


class EmailServiceInterface(ABC):

    @abstractmethod
    def send_email(self,to:str,subject:str,body:Union[str, Template])->bool:
        pass
