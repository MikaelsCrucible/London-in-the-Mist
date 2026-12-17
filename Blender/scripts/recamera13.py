"""Station revisions follow the surveyed structures. Never shift the official view or the walk references."""
def refit_stations():
 def fit(key,origin,target,lens=None,shift=None):
  cam=next(o for o in S.objects if o.name.startswith(str(key)+' |'))
  assert cam.type=='CAMERA' and not cam.parent
  cam['Survey fixed']=True;cam.location=origin;cam.rotation_euler=(vec(target)-vec(origin)).to_track_quat('-Z','Y').to_euler()
  if lens:cam.data.lens=lens
  if shift is not None:cam.data.shift_y=shift
 for key,at,to in [
  (26,(9.097,-3.179,-64.848),(1.205,1.113,-65.271)),
  (52,(-20.745,9.136,-53.78),(-3.36,18.274,-57.311)),
  (54,(27.742,12.311,-66.77),(12.381,.29,-64.882)),
  (55,(38.426,18.472,-66.762),(27,9,-54)),
  (56,(-51.2,12.22,-65.9),(0,0,-60.55)),
  (92,(7.98,4,-64.987),(.01,0,-64.985)),
  (266,(32.669,-8.172,-66.786),(19.889,.211,-65.583)),
  (267,(28.211,-10.317,-66.791),(21.412,5.157,-65.219)),
  (273,(-12.618,8.493,-60.178),(-3.762,16.499,-60.743)),
  (274,(34.238,18.404,-66.756),(35.429,12.631,-67.315)),
  (276,(-7.841,-6.732,-64.792),(.119,.474,-65.061)),
  (277,(-13.151,-20.718,-61.169),(-2.597,-12.471,-60.461))]:
  fit(key,ez(*at),ez(*to))
 fit(119,(-166.133,-532.46,60.187),(-236.75,-505.75,55.44),21)
 fit(120,(-191.33,-511.03,63.592),(-236.75,-505.755,61.25),48)
 camera('332 | Upper bearing',ez(-13,8,55),ez(-1,0,65),31)
 camera('333 | Spindle and stays',ez(-19,-16,-8),ez(.23,0,-.51),34)
 camera('334 | Steel above the river',ez(-11.022,2.024,-64.89),ez(-1,3.078,-34.386),16)
 camera('335 | Marble shoe',ez(41.275,-16.9,-66.729),ez(35.611,-11.537,-66.882),38)
 camera('336 | County Hall lantern',ch(17,147,66.52),ch(24.876,112.367,42.57),28)
 camera('337 | Copper seams',ch(19,125,51.262),ch(24.876,112.367,52.056),28)
 camera('338 | Lantern tracery',(-220.528,-516.281,62.932),(-236.75,-505.75,62.014),31)
 camera('339 | Spire and valley',(-216.856,-510.271,72.726),(-236.75,-505.75,73.161),20)
 camera('340 | Open gallery',(-215.729,-510.883,44.731),(-236.75,-505.75,46.062),22)
 camera('341 | The crossing tower',(-68.48,-450.328,14.691),(-236.75,-505.75,56.93),62)
 camera('342 | Gables across the gardens',wc(78.416,-95.3,13.65),wc(76.63,10.741,40.677),51)
 camera('343 | The south lantern',wc(29.72,-21,43.116),wc(51.95,14.63,43.165),22,.031)
 camera('344 | Looking along the terrace',wc(2.69,2.054,6.219),wc(23.489,5.377,9.428),23,.053)
 camera('345 | Waterhouse belfry',wc(137.311,-25.755,24.86),wc(156.271,9.926,32.921),24,.023)
 camera('346 | Projecting ironwork',wc(82.199,.85,22.471),wc(85.032,7.829,23.765),31)
 sys.path.insert(0,str(ROOT/'scripts'))
 import surveycam
 report=surveycam.check()
 (ROOT/'logs/pose-build.json').write_text(json.dumps(report,indent=1,ensure_ascii=False),encoding='utf8')
refit_stations()

