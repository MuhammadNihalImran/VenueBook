import os

def fix_env():
    env_path = '.env'
    new_url = "DATABASE_URL=postgresql://postgres.mutaammutwwqsayywyqd:Amaan%254027665@aws-1-ap-southeast-1.pooler.supabase.com:6543/postgres"
    
    with open(env_path, 'r') as f:
        lines = f.readlines()
    
    new_lines = []
    found = False
    for line in lines:
        if line.strip().startswith('DATABASE_URL='):
            new_lines.append(new_url + '\n')
            found = True
        else:
            new_lines.append(line)
            
    if not found:
        new_lines.append(new_url + '\n')
        
    with open(env_path, 'w') as f:
        f.writelines(new_lines)
        
    print("✅ .env updated successfully!")

if __name__ == "__main__":
    fix_env()
