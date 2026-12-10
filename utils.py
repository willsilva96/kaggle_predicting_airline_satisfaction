import os
from dotenv import load_dotenv




def get_env_var(
        var_name: str
) -> str:

    load_dotenv()

    var = os.getenv(var_name)
    if var is None or not var.strip():
        raise ValueError(
            f"[Config Erro] The required enviroment variable {var_name} was not found or is empty" 
        )

    return var.strip()