# SPDX-License-Identifier: AGPL-3.0-or-later
# (c) 2026 Steven V. Crawford-Maggard / EvezArt
import json, subprocess
URL='https://www.namus.gov/api/CaseSets/NamUs/MissingPersons/Search'
ids=[]; skip=0; take=500; total=None
while True:
    body=json.dumps({"pagination":{"skip":skip,"take":take},"projections":["namus2Number"]})
    out=subprocess.run(['curl','-s','-m','120','-X','POST',URL,'-H','Content-Type: application/json','-H','Accept: application/json','-d',body],capture_output=True,text=True).stdout
    d=json.loads(out); total=d['count']; res=d.get('results',[])
    if not res: break
    ids+=[r['namus2Number'] for r in res]; skip+=take
    if skip>=total: break
json.dump({'count_reported':total,'ids':ids},open('ids.json','w'))
print('ids',len(ids),'reported',total)
