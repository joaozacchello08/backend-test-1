from supabase import create_client, Client
import os
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL=os.getenv("SUPABASE_PROJECT_URL")
SUPABASE_KEY = os.getenv("SUPABASE_PROJECT_ANON_KEY")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

#region table editor
# # insert a new row
# new_row = { "first_name": "Leoviado" }
# supabase.table('demo-table').insert(new_row).execute()

# # update a new row
# new_row = { "first_name": "Leoviado" }
# supabase.table('demo-table').update(new_row).eq('id', 2).execute()

# # delete new row
# supabase.table('demo-table').delete().eq('id', 2).execute()

# # get everything in the db
# result = supabase.table('demo-table').select('*').execute()
# print(result)
#endregion

#region bucket - free file storage lol
# response = supabase.storage.from_('demo-bucket').get_public_url('sabrina1.jpg')
# print(response)
#endregion
