from dataclasses import dataclass

@dataclass
class AppConfig:
    
    title = "Art to Tale Generator"
    theme = "freddyaboulton/dracula_revamped"
    css = "style.css"
    I2T_API_URL = "https://api-inference.huggingface.co/models/Salesforce/blip-image-captioning-large" #os.getenv("I2T_API_URL")

# Initialize the database connection
app_config = AppConfig()
