import argparse

def create_ansible_variable_file(filename, db_host, db_port, web_server):
    variable_content = f"""
    ---
    # Simple Ansible Variables
    # General Settings
    app_name: "MyApp"
    app_version: "1.0.0"
    
    # Database Settings
    db_host: "{db_host}"
    db_port: "{db_port}"
    db_name: "myapp_db"
    db_user: "myapp_user"
    db_password: "secure_password"
    
    # Web server settings
    web_server: "{web_server}"
    web_server_port: 80
    
    # Other settings
    debug_mode: true
    """
    with open(filename,'w') as file:
        file.write(variable_content.strip())

    print(f"Sample Ansible variable file '{filename}' created successfully.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Generate a simple Ansible variable YAML file.')
    parser.add_argument('--file_name', type=str, default='sample_vars.yml', help='Name of the variable file')
    parser.add_argument('--db_host', type=str, required=True, help='Database host')
    parser.add_argument('--db_port', type=str, required=True, help='Database port')
    parser.add_argument('--web_server', type=str, required=True, help='web server')
    
    args = parser.parse_args()
    
    create_ansible_variable_file(args.file_name, args.db_host, args.db_port, args.web_server)
    # Example usage:
    # python ansible_generator.py --db_host bitroid --db_port 6603 --web_server apache2
