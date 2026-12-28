def credit_score(c):
    score=50+min(30,c["paid_on_time"]*2)-c["late_payments"]*8-max(0,c["exposure_eur"]-100000)/10000
    return max(0,min(100,round(score,1)))
def terms(score):
    if score>=75: return {"days":60,"action":"approve"}
    if score>=50: return {"days":30,"action":"approve_with_limit"}
    return {"days":0,"action":"prepay_or_insure"}
def shipment_risk(delay_days,stock_cover_days):
    if delay_days>stock_cover_days: return "critical"
    if delay_days>=3: return "watch"
    return "normal"
if __name__=="__main__":
    s=credit_score({"paid_on_time":10,"late_payments":1,"exposure_eur":80000}); print(s,terms(s),shipment_risk(6,4))
