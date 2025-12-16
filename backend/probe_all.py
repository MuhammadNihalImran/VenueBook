import psycopg
import sys
import socket

def probe_all():
    project = "mutaammutwwqsayywyqd"
    password = "Amaan%4027665"
    
    # List of all Supabase regions
    regions = [
        "us-east-1", "us-east-2", "us-west-1", "us-west-2",
        "ap-southeast-1", "ap-southeast-2", "ap-northeast-1", "ap-northeast-2", "ap-south-1",
        "eu-west-1", "eu-west-2", "eu-central-1", "eu-west-3",
        "ca-central-1", "sa-east-1"
    ]
    
    print(f"🌍 Starting global probe for project {project}...")
    sys.stdout.flush()
    
    found_region = None
    
    for r in regions:
        host = f"aws-0-{r}.pooler.supabase.com"
        print(f"👉 Checking {r}...", end=" ")
        
        # 1. DNS Check (Fastest)
        try:
            socket.gethostbyname(host)
        except:
            print("❌ DNS Failed")
            continue

        # 2. Connection Check
        conn_str = f"postgresql://postgres.{project}:{password}@{host}:6543/postgres"
        try:
            conn = psycopg.connect(conn_str, connect_timeout=3)
            print("✅ SUCCESS! Connected!")
            conn.close()
            found_region = r
            break
        except Exception as e:
            msg = str(e)
            if "password authentication failed" in msg:
                 print("✅ FOUND! (Auth failed but Server found)")
                 found_region = r
                 break
            elif "Tenant or user not found" in msg:
                 print("❌ Wrong Tenant")
            else:
                 print(f"❌ Error: {msg}")
        sys.stdout.flush()

    if found_region:
        print(f"\n🎉 FOUND REGION: {found_region}")
        return found_region
    else:
        print("\n❌ Could not find project in ANY region.")
        return None

if __name__ == "__main__":
    region = probe_all()
    if region:
        # Generate the correct URL
        correct_url = f"postgresql://postgres.mutaammutwwqsayywyqd:Amaan%4027665@aws-0-{region}.pooler.supabase.com:6543/postgres"
        print("\n👇 CORRECT URL 👇")
        print(correct_url)
