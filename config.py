from dataclasses import dataclass

@dataclass
class AppConfig:
    
    title = "Art to Tale Generator"
    theme = "freddyaboulton/dracula_revamped"
    css = "style.css"
app_config = AppConfig()
