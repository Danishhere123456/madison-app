package com.danish.madison;

import android.app.Notification;
import android.content.Context;
import android.location.Address;
import android.location.Geocoder;
import android.location.Location;
import android.location.LocationListener;
import android.location.LocationManager;
import android.os.Build;
import android.os.Bundle;
import android.os.SystemClock;
import java.util.List;
import java.util.Locale;
import java.util.TimeZone;
import org.json.JSONObject;

/** Where this phone is, for the first clock and the prayer times and for nothing else. Only the rough area is asked for and kept, about a kilometer wide; the picture and the weather stay in Madison. */
final class Here {
  static final String ROUGH = "android.permission.ACCESS_COARSE_LOCATION", ALWAYS = "android.permission.ACCESS_BACKGROUND_LOCATION"; private static final long OLD = 30 * 60000L; private static final float MOVED = 8000; private static long asked = -1, seen = -1;
  static boolean may(Context c) { return c.checkSelfPermission(ROUGH) == 0; }
  /** Also while no screen of the app is open? */
  static boolean always(Context c) { return may(c) && (Build.VERSION.SDK_INT < 29 || c.checkSelfPermission(ALWAYS) == 0); }
  /** Do the prayers follow the phone? */
  static boolean wanted(Context c) { return !"madison".equals(Store.obj(c, "madSet").optString("where")); }
  /** While the home screen is in sight, at most every half hour. */
  static void now_and_then(Context c) { long n = SystemClock.elapsedRealtime(); if (!always(c) || seen >= 0 && n - seen < OLD) return; seen = n; look(c); }

  /** What the phone already knows is used at once. If that is old, it is asked once for something newer; no satellites, so this costs next to nothing. */
  static void look(final Context c) {
    if (!may(c)) return;
    try {
      final LocationManager m = (LocationManager) c.getSystemService(Context.LOCATION_SERVICE); Location best = null; final java.util.ArrayList<String> by = new java.util.ArrayList<String>(); final boolean[] got = {false};
      for (String p : m.getAllProviders()) { try { Location l = m.getLastKnownLocation(p); if (l != null && (best == null || l.getTime() > best.getTime())) best = l; if (m.isProviderEnabled(p) && ("fused".equals(p) || "network".equals(p))) by.add(p); } catch (SecurityException e) { /* that one wants more than the rough area */ } }
      JSONObject was = Store.obj(c, "place"); String z = was.optString("tz"); boolean travelled = !z.isEmpty() && !z.equals(TimeZone.getDefault().getID()); long age = best == null ? Long.MAX_VALUE : System.currentTimeMillis() - best.getTime();
      // after a flight the phone may still remember the old city: then only something new counts
      if (best != null && best.getTime() > was.optLong("fix") && (!travelled || age < 10 * 60000L)) found(c, best);
      long n = SystemClock.elapsedRealtime(); if (!travelled && age < (Pulse.front() ? OLD / 6 : OLD) || asked >= 0 && n - asked < 45000) return; asked = n;
      final LocationListener ear = new LocationListener() {
        @Override public void onLocationChanged(Location l) { try { m.removeUpdates(this); } catch (Exception e) { /* it was only this one */ } if (l != null) { got[0] = true; found(c, l); } }
        @Override public void onStatusChanged(String p, int s, Bundle b) {} @Override public void onProviderEnabled(String p) {} @Override public void onProviderDisabled(String p) {}
      };
      if (Store.p(c).getBoolean("test", false)) android.util.Log.i("Madison", "place: asking " + by + ", known " + best);
      for (String p : by) try { m.requestSingleUpdate(p, ear, android.os.Looper.getMainLooper()); } catch (Exception e) { /* the next one then */ }
      // no network answers: with the app open the satellites may say it, but only then
      Web.MAIN.postDelayed(new Runnable() { public void run() { if (!got[0] && Pulse.front()) try { m.requestSingleUpdate("gps", ear, android.os.Looper.getMainLooper()); } catch (Exception e) { /* without them */ } } }, by.isEmpty() ? 0 : 7000); Web.MAIN.postDelayed(new Runnable() { public void run() { try { m.removeUpdates(ear); } catch (Exception e) { /* already gone */ } } }, 40000);
    } catch (Exception e) { Store.note(c, "where the phone is", e); }
  }

  /** Only a real move counts: more than eight kilometers, or another time zone. */
  private static void found(final Context c, final Location l) {
    final JSONObject was = Store.obj(c, "place"); final String tz = TimeZone.getDefault().getID(); float[] far = {Float.MAX_VALUE}; if (was.has("lat")) Location.distanceBetween(was.optDouble("lat"), was.optDouble("lng"), l.getLatitude(), l.getLongitude(), far);
    // the clock has changed but the place has not: an old position, unless that clock fits the place (which happens when the position came first and the clock a moment later)
    if (far[0] < MOVED && !tz.equals(was.optString("tz")) && !fits(l.getLongitude())) return;
    if (far[0] < MOVED && tz.equals(was.optString("tz"))) { if (!was.optBoolean("named", false)) name(c, was); return; }
    try { JSONObject o = new JSONObject().put("lat", Math.round(l.getLatitude() * 100) / 100.0).put("lng", Math.round(l.getLongitude() * 100) / 100.0).put("tz", tz).put("name", tz.substring(tz.lastIndexOf('/') + 1).replace('_', ' ')).put("fix", l.getTime()); if (far[0] < MOVED) o.put("name", was.optString("name")).put("cc", was.optString("cc")).put("named", was.optBoolean("named")); name(c, o); } catch (Exception e) { Store.note(c, "where the phone is", e); }
  }
  /** Can the phone's clock be the one of a place at this longitude? The sun moves on by an hour every fifteen degrees, and no country is more than three and a half hours away from it. */
  private static boolean fits(double lng) { double h = TimeZone.getDefault().getOffset(System.currentTimeMillis()) / 3600000.0 - lng / 15; h = ((h + 12) % 24 + 24) % 24 - 12; return Math.abs(h) <= 3.5; }
  /** Give the place its name, then let everything know. */
  private static void name(final Context c, final JSONObject o) {
    new Thread("place") { @Override public void run() {
      String before = Store.get(c, "place"); try { List<Address> a = Geocoder.isPresent() ? new Geocoder(c, Locale.US).getFromLocation(o.getDouble("lat"), o.getDouble("lng"), 1) : null; if (a != null && !a.isEmpty()) { Address q = a.get(0); String n = q.getLocality(); if (n == null) n = q.getSubAdminArea(); if (n == null) n = q.getAdminArea(); if (n != null) o.put("name", n).put("named", true); if (q.getCountryCode() != null) o.put("cc", q.getCountryCode()); } } catch (Exception e) { /* offline: the name of the time zone does for now */ }
      if (o.toString().equals(before)) return; Store.set(c, "place", o.toString()); android.util.Log.i("Madison", "prayer times now for " + o.optString("name"));
      Web.MAIN.post(new Runnable() { public void run() { Pray.nm(c).cancel(8); Widgets.glass(c); String js = "window.__place&&__place()"; if (Pulse.front()) Page.tell(js); if (Wall.seen()) Wall.tell(js); if (!Pulse.front() && !Wall.seen()) Widgets.paint(c, true, new Runnable() { public void run() { Pray.plan(c); Widgets.overlays(c); } }); } });
    } }.start();
  }
  /** Another time zone, but the phone may only say where it is while the app is open: then one quiet line asks to open it. */
  static void travelled(Context c) {
    if (!wanted(c) || !may(c) || always(c) || !Store.on(c, "start") && !Store.on(c, "end")) return; String z = Store.obj(c, "place").optString("tz"); if (z.isEmpty() || z.equals(TimeZone.getDefault().getID())) { Pray.nm(c).cancel(8); return; }
    try { Notification.Builder b = Notification.Builder.class.getConstructor(Context.class, String.class).newInstance(c, "pray"); Notification.Builder.class.getMethod("setTimeoutAfter", long.class).invoke(b, 24 * 3600000L); Pray.nm(c).notify(8, b.setSmallIcon(R.drawable.ic_note).setColor(0xFF33408A).setContentTitle("New place, new prayer times").setContentText("Open Madison once so they follow you here").setContentIntent(Widgets.open(c, false)).setAutoCancel(true).build()); } catch (Exception e) { Store.note(c, "the note about a new place", e); }
  }
}
