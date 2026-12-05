import random, csv
from datetime import date, datetime, timedelta
random.seed(2026)
REPORT=datetime(2026,6,30,23,59,59)
HUBS=[('H01','Delhi'),('H02','Mumbai'),('H03','Bengaluru')]
DEST={'H01':['Gurugram','Noida','Jaipur','Chandigarh','Lucknow','Agra','Meerut','Dehradun'],
'H02':['Thane','Navi Mumbai','Pune','Nashik','Surat','Kolhapur','Aurangabad','Vasai'],
'H03':['Mysuru','Hosur','Tumakuru','Mangaluru','Hubballi','Chennai','Kochi','Hyderabad']}
DIST={'Gurugram':32,'Noida':28,'Jaipur':280,'Chandigarh':250,'Lucknow':550,'Agra':230,'Meerut':70,'Dehradun':245,
'Thane':25,'Navi Mumbai':30,'Pune':150,'Nashik':170,'Surat':280,'Kolhapur':375,'Aurangabad':335,'Vasai':50,
'Mysuru':145,'Hosur':40,'Tumakuru':70,'Mangaluru':350,'Hubballi':410,'Chennai':350,'Kochi':550,'Hyderabad':570}
FN=['Ravi','Sunil','Ajay','Vijay','Mohan','Ramesh','Suresh','Dinesh','Manoj','Anil','Pradeep','Sanjay','Rajesh','Kiran','Arun','Naveen','Imran','Salman','Harish','Gopal','Satish','Mahesh','Yogesh','Ganesh']
LN=['Kumar','Singh','Yadav','Patil','Shinde','Pawar','Reddy','Naik','Gowda','Sharma','Verma','Khan','Jadhav','More','Rao','Das']
dirty=lambda s,u=1: (s.upper() if u else s.lower()) if random.random()<0.12 else (' '+s+' ' if random.random()<0.08 else s)
routes=[];n=0
for h,hn in HUBS:
    for d in DEST[h]:
        n+=1; km=DIST[d]; rt='CITY' if km<=75 else 'INTERCITY'
        routes.append(dict(route_id=f'R{n:03d}',origin_hub_id=h,origin_hub_name=hn,destination_city=d,distance_km=km,route_type=rt,standard_hours=round(km/(22 if rt=='CITY' else 48)+(1.5 if rt=='CITY' else 3),1)))
drivers=[];n=0
for h,hn in HUBS:
    for _ in range(15):
        n+=1
        drivers.append(dict(driver_id=f'D{n:03d}',driver_name=random.choice(FN)+' '+random.choice(LN),hub_id=h,hub_name=hn,experience_years=random.choice([1,1,2,3,4,5,6,8,10,12,15]),hire_date=(date(2012,1,1)+timedelta(days=random.randint(0,4400))).isoformat(),driver_status=random.choices(['ACTIVE','ON_LEAVE','INACTIVE'],[0.88,0.08,0.04])[0]))
vehicles=[];n=0
for h,hn in HUBS:
    for i in range(12):
        n+=1; vt=['BIKE']*4+['VAN']*5+['TRUCK']*3
        t=vt[i]; cap={'BIKE':25,'VAN':800,'TRUCK':5000}[t]
        old=(n in (5,17,29))
        vehicles.append(dict(vehicle_id=f'V{n:03d}',registration_number=f'{["DL","MH","KA"][HUBS.index((h,hn))]}{random.randint(1,50):02d}{random.choice("ABCDEFGH")}{random.choice("KLMNPQRS")}{random.randint(1000,9999)}',vehicle_type=t,hub_id=h,hub_name=hn,capacity_kg=cap,purchase_date=(date(2015,6,1) if old else date(2019,1,1)+timedelta(days=random.randint(0,2200))).isoformat(),vehicle_status=random.choices(['ACTIVE','MAINTENANCE','RETIRED'],[0.9,0.08,0.02])[0],_old=old))
bad_drivers={'D004':2.6,'D021':2.2,'D037':2.0}
bad_routes={'R012':2.2,'R019':1.8,'R007':1.6}
dels=[];n=0
for r in routes:
    byh=[d for d in drivers if d['hub_id']==r['origin_hub_id'] and d['driver_status']=='ACTIVE']
    vh=[v for v in vehicles if v['hub_id']==r['origin_hub_id'] and v['vehicle_status']=='ACTIVE' and (v['vehicle_type']!='TRUCK' if r['route_type']=='CITY' and False else True)]
    r['_d']=byh;r['_v']=vh
nd=4400
start=datetime(2026,1,1)
for i in range(nd):
    r=random.choices(routes,[3 if x['route_type']=='CITY' else 1.4 for x in routes])[0]
    d=random.choice(r['_d'])
    pool=[v for v in r['_v'] if (v['vehicle_type']!='TRUCK' if r['route_type']=='CITY' else v['vehicle_type']!='BIKE')]
    v=random.choice(pool)
    disp=start+timedelta(days=random.randint(0,180),hours=random.randint(6,15),minutes=random.randint(0,59),seconds=random.randint(0,59))
    disp=disp.replace(microsecond=0)
    prom=disp+timedelta(hours=r['standard_hours']+random.choice([0,1,2]))
    wt=round(random.uniform(0.5,20) if v['vehicle_type']=='BIKE' else random.uniform(20,600) if v['vehicle_type']=='VAN' else random.uniform(500,4500),1)
    wt=min(wt,v['capacity_kg'])
    p=0.10 if r['route_type']=='CITY' else 0.20
    p*=bad_drivers.get(d['driver_id'],1.0)*bad_routes.get(r['route_id'],1.0)
    if d['experience_years']<=1: p*=1.5
    if r['origin_hub_id']=='H02': p*=1.35
    if v['_old']: p*=2.2
    if disp.month==6 and r['origin_hub_id']=='H02': p*=1.4
    p=min(p,0.85)
    status='DELIVERED';act=None;reason=''
    u=random.random()
    if prom>REPORT or disp>datetime(2026,6,29,12): status='IN_TRANSIT'
    elif u<0.025: status='FAILED';reason=random.choice(['CUSTOMER_UNAVAILABLE','ADDRESS_ISSUE'])
    elif random.random()<p:
        w={'TRAFFIC':3,'WEATHER':1.0+(2.5 if disp.month>=6 else 0),'VEHICLE_BREAKDOWN':1+(8 if v['_old'] else 0),'CUSTOMER_UNAVAILABLE':1.5,'ADDRESS_ISSUE':1}
        if r['route_type']=='CITY': w['TRAFFIC']=5
        reason=random.choices(list(w),list(w.values()))[0]
        act=prom+timedelta(minutes=random.randint(20,420 if reason!='VEHICLE_BREAKDOWN' else 600))
    else:
        act=prom-timedelta(minutes=random.randint(5,int(r['standard_hours']*60*0.3)+10))
        if act<=disp: act=disp+timedelta(minutes=30)
    if status=='DELIVERED' and act>REPORT: status='IN_TRANSIT';act=None;reason=''
    n+=1
    dels.append(dict(delivery_id=f'DL{n:06d}',route_id=r['route_id'],driver_id=d['driver_id'],vehicle_id=v['vehicle_id'],dispatch_time=disp.strftime('%Y-%m-%d %H:%M:%S'),promised_delivery_time=prom.strftime('%Y-%m-%d %H:%M:%S'),actual_delivery_time=act.strftime('%Y-%m-%d %H:%M:%S') if act else '',package_weight_kg=wt,delivery_status=status,delay_reason=reason))
# messiness
for x in drivers: x['driver_name']=dirty(x['driver_name']);x['hub_name']=dirty(x['hub_name']);x['driver_status']=dirty(x['driver_status'],0)
for x in vehicles: x['hub_name']=dirty(x['hub_name']);x['vehicle_type']=dirty(x['vehicle_type'],0);x['vehicle_status']=dirty(x['vehicle_status'],0)
for x in routes: x['origin_hub_name']=dirty(x['origin_hub_name']);x['destination_city']=dirty(x['destination_city']);x['route_type']=dirty(x['route_type'],0)
for x in dels: x['delivery_status']=dirty(x['delivery_status'],0);x['delay_reason']=dirty(x['delay_reason'],0) if x['delay_reason'] else ''
pick=lambda rows,k: random.sample(range(len(rows)),k)
for i in pick(drivers,2): drivers[i]['driver_name']=''
drivers[pick(drivers,1)[0]]['driver_id']=''
for i in pick(drivers,2): drivers[i]['experience_years']=random.choice([-3,75])
for i in pick(drivers,2): drivers[i]['hire_date']='2099-01-01'
drivers[pick(drivers,1)[0]]['driver_status']='RETIRED'
drivers+= [dict(drivers[i]) for i in pick(drivers,2)]
vehicles[pick(vehicles,1)[0]]['registration_number']=''
for i in pick(vehicles,2): vehicles[i]['capacity_kg']=0
vehicles[pick(vehicles,1)[0]]['vehicle_type']='HOVERCRAFT'
vehicles[pick(vehicles,1)[0]]['purchase_date']='31/31/2020'
vehicles+= [dict(vehicles[i]) for i in pick(vehicles,2)]
routes[pick(routes,1)[0]]['distance_km']=-5
routes[pick(routes,1)[0]]['route_type']='AIR'
routes[pick(routes,1)[0]]['standard_hours']=0
routes+= [dict(routes[i]) for i in pick(routes,1)]
for i in pick(dels,6): dels[i]['route_id']=''
for i in pick(dels,6): dels[i]['driver_id']=''
for i in pick(dels,5): dels[i]['vehicle_id']=''
for i in pick(dels,8): dels[i]['dispatch_time']='2026-02-30 10:00:00'
for i in pick(dels,10):
    dels[i]['promised_delivery_time']=dels[i]['dispatch_time']
for i in pick(dels,8): dels[i]['package_weight_kg']=random.choice([-2,0])
for i in pick(dels,12):
    if dels[i]['delivery_status'].strip().upper()=='DELIVERED': dels[i]['actual_delivery_time']=''
for i in pick(dels,8): dels[i]['delay_reason']='ALIEN_ATTACK'
for i in pick(dels,6): dels[i]['delivery_status']='LOST'
for i in pick(dels,40): dels.append(dict(dels[i]))
random.shuffle(dels)
def w(name,rows,cols):
    with open('data/'+name,'w',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=cols,extrasaction='ignore');wr.writeheader();wr.writerows(rows)
w('drivers.csv',drivers,['driver_id','driver_name','hub_id','hub_name','experience_years','hire_date','driver_status'])
w('vehicles.csv',vehicles,['vehicle_id','registration_number','vehicle_type','hub_id','hub_name','capacity_kg','purchase_date','vehicle_status'])
w('routes.csv',routes,['route_id','origin_hub_id','origin_hub_name','destination_city','distance_km','route_type','standard_hours'])
w('deliveries.csv',dels,['delivery_id','route_id','driver_id','vehicle_id','dispatch_time','promised_delivery_time','actual_delivery_time','package_weight_kg','delivery_status','delay_reason'])
print(len(drivers),len(vehicles),len(routes),len(dels))
