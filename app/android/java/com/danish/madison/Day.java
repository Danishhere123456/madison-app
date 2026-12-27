package com.danish.madison;

import android.content.ContentUris;
import android.content.Context;
import android.database.Cursor;
import android.net.Uri;
import java.io.BufferedReader;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.net.HttpURLConnection;
import java.net.URL;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Calendar;
import java.util.Collections;
import java.util.Comparator;
import java.util.Date;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;
import java.util.TimeZone;
import org.json.JSONArray;
import org.json.JSONObject;

/** What the calendar holds today. It comes from the calendars Outlook keeps on this phone, or from Outlook's own private calendar link. Nothing of it leaves the phone. */
final class Day {
  static final class Ev { String title = "", place = ""; long from, to; boolean all, maybe; int color; }
  final List<Ev> timed = new ArrayList<Ev>(), whole = new ArrayList<Ev>(); Ev morrow; boolean linked; long t0, now;
  static final String OUT = "com.microsoft.office.outlook";
  static final Uri CAL = Uri.parse("content://com.android.calendar/calendars"), INST = Uri.parse("content://com.android.calendar/instances/when");

  static long midnight(long t) { Calendar k = Calendar.getInstance(Store.MADISON); k.setTimeInMillis(t); k.set(Calendar.HOUR_OF_DAY, 0); k.set(Calendar.MINUTE, 0); k.set(Calendar.SECOND, 0); k.set(Calendar.MILLISECOND, 0); return k.getTimeInMillis(); }
  static boolean may(Context c) { return c.checkPermission("android.permission.READ_CALENDAR", android.os.Process.myPid(), android.os.Process.myUid()) == 0; }

  static Day today(Context c) { long n = System.currentTimeMillis(); Day d = of(c, n); if (d.linked && d.next() == null) { Day m = of(c, midnight(d.t0 + 30 * 3600000L) + 1000); if (!m.timed.isEmpty()) d.morrow = m.timed.get(0); } return d; }
  private static Day of(Context c, long now) {
    Day d = new Day(); d.now = now; d.t0 = midnight(d.now); long t1 = midnight(d.t0 + 30 * 3600000L); Set<String> seen = new HashSet<String>();
    if (may(c)) try { List<Long> use = use(c); if (!use.isEmpty()) { d.linked = true; phone(c, d, d.t0, t1, new HashSet<Long>(use), seen); } } catch (Exception e) { Store.note(c, "reading the calendar", e); }
    if (Store.get(c, "dayLink") != null) try { File f = file(c); if (f.exists()) { d.linked = true; BufferedReader r = new BufferedReader(new InputStreamReader(new FileInputStream(f), "UTF-8")); Ics.read(r, d, d.t0, t1, seen); r.close(); } } catch (Exception e) { Store.note(c, "reading the calendar link", e); }
    Collections.sort(d.timed, new Comparator<Ev>() { public int compare(Ev a, Ev b) { return a.from != b.from ? Long.compare(a.from, b.from) : Long.compare(b.to, a.to); } }); return d;
  }
  /** Twice the same thing, from two calendars, shows once. */
  static void add(Day d, Ev e, Set<String> seen) { if (e.title == null || e.title.trim().isEmpty()) e.title = "Busy"; e.title = e.title.trim(); String k = e.title.toLowerCase(Locale.US) + (e.all ? "all" : e.from + "-" + e.to); if (seen.add(k)) (e.all ? d.whole : d.timed).add(e); }

  // ---- the calendars on this phone ----
  static final class Cal { long id; String name, account, type; boolean visible; int color; boolean outlook() { String t = (type + "").toLowerCase(Locale.US); return t.contains("outlook") || t.contains("exchange") || t.contains("microsoft") || t.contains("eas"); } }
  static List<Cal> calendars(Context c) {
    List<Cal> l = new ArrayList<Cal>(); if (!may(c)) return l; Cursor q = null;
    try { q = c.getContentResolver().query(CAL, new String[] {"_id", "calendar_displayName", "account_name", "account_type", "visible", "calendar_color"}, null, null, null); while (q != null && q.moveToNext()) { Cal k = new Cal(); k.id = q.getLong(0); k.name = q.getString(1); k.account = q.getString(2); k.type = q.getString(3); k.visible = q.getInt(4) != 0; k.color = q.getInt(5); l.add(k); } } catch (Exception e) { Store.note(c, "the list of calendars", e); } finally { if (q != null) q.close(); } return l;
  }
  /** Outlook's calendars if there are any, else every visible one; and always what was switched on or off by hand. */
  static List<Long> use(Context c) {
    List<Cal> l = calendars(c); boolean any = false; for (Cal k : l) any |= k.outlook(); JSONObject by = Store.obj(c, "dayCals"); List<Long> r = new ArrayList<Long>(); for (Cal k : l) if (by.has("" + k.id) ? by.optBoolean("" + k.id) : any ? k.outlook() : k.visible) r.add(k.id); return r;
  }
  static void pick(Context c, String id, boolean on) { try { JSONObject o = Store.obj(c, "dayCals"); o.put(id, on); Store.set(c, "dayCals", o.toString()); } catch (Exception e) { /* it stays as it was */ } }
  private static void phone(Context c, Day d, long a, long b, Set<Long> use, Set<String> seen) {
    Uri.Builder u = INST.buildUpon(); ContentUris.appendId(u, a - 86400000L); ContentUris.appendId(u, b + 86400000L); Cursor q = null;
    try {
      q = c.getContentResolver().query(u.build(), new String[] {"title", "begin", "end", "allDay", "calendar_id", "displayColor", "eventLocation", "selfAttendeeStatus", "eventStatus"}, null, null, "begin ASC"); TimeZone utc = TimeZone.getTimeZone("UTC");
      while (q != null && q.moveToNext()) {
        if (!use.contains(q.getLong(4)) || q.getInt(7) == 2 || q.getInt(8) == 2) continue; Ev e = new Ev(); e.title = q.getString(0); e.from = q.getLong(1); e.to = q.getLong(2); e.all = q.getInt(3) != 0; e.color = q.getInt(5); e.place = q.getString(6); e.maybe = q.getInt(7) == 4;
        if (e.all) { SimpleDateFormat s = new SimpleDateFormat("yyyy-MM-dd", Locale.US); s.setTimeZone(utc); String day = Store.day(d.now); if (day.compareTo(s.format(new Date(e.from))) < 0 || day.compareTo(s.format(new Date(Math.max(e.from, e.to - 1)))) > 0) continue; } else if (e.to <= a && e.from < a || e.from >= b || e.to - e.from >= 23 * 3600000L && (e.all = true) && (e.to <= a || e.from >= b)) continue;
        add(d, e, seen);
      }
    } finally { if (q != null) q.close(); }
  }

  // ---- Outlook's private link ----
  static File file(Context c) { return new File(c.getFilesDir(), "calendar.ics"); }
  static boolean old(Context c, long most) { return Store.get(c, "dayLink") != null && System.currentTimeMillis() - Store.p(c).getLong("dayAt", 0) > most; }
  /** A new link: try it first, keep it only if a calendar is there. An empty one takes the link away. */
  static void link(final Context c, final String u, final Runnable then) {
    Web.NET.execute(new Runnable() { public void run() {
      String s = u == null ? "" : u.trim().replaceFirst("^webcals?://", "https://"); Store.p(c).edit().remove("dayWhy").apply();
      if (s.isEmpty()) { Store.p(c).edit().remove("dayLink").remove("dayAt").apply(); file(c).delete(); then.run(); return; }
      if (s.endsWith(".html")) s = s.substring(0, s.length() - 5) + ".ics"; String was = Store.get(c, "dayLink"); Store.p(c).edit().putString("dayLink", s).commit();
      if (!s.startsWith("https://") || !fetch(c)) { android.content.SharedPreferences.Editor e = Store.p(c).edit().putString("dayWhy", s.startsWith("https://") ? "No calendar came back from this link" : "This is not a calendar link"); if (was == null) e.remove("dayLink"); else e.putString("dayLink", was); e.commit(); } then.run();
    } });
  }
  static boolean fetch(Context c) {
    HttpURLConnection h = null; File t = new File(c.getFilesDir(), "calendar.new");
    try {
      String u = Store.get(c, "dayLink"); if (u == null) return false; for (int hop = 0; ; hop++) { h = (HttpURLConnection) new URL(u).openConnection(); h.setConnectTimeout(12000); h.setReadTimeout(20000); h.setRequestProperty("Accept", "text/calendar"); h.setInstanceFollowRedirects(false); int k = h.getResponseCode(); if (k >= 300 && k < 400 && hop < 4) { String to = h.getHeaderField("Location"); h.disconnect(); if (to == null) return false; u = new URL(new URL(u), to).toString(); if (!u.startsWith("https://")) return false; continue; } if (k != 200) return false; break; }
      InputStream i = h.getInputStream(); FileOutputStream o = new FileOutputStream(t); byte[] b = new byte[16384]; int n; long all = 0; boolean good = false; while ((n = i.read(b)) > 0) { if (all == 0) good = new String(b, 0, Math.min(n, 400), "UTF-8").contains("BEGIN:VCALENDAR"); all += n; if (all > 24e6) break; o.write(b, 0, n); } o.close(); i.close(); if (!good) { t.delete(); return false; }
      file(c).delete(); if (!t.renameTo(file(c))) return false; Store.p(c).edit().putLong("dayAt", System.currentTimeMillis()).apply(); return true;
    } catch (Exception e) { t.delete(); android.util.Log.w("Madison", "the calendar link did not answer: " + e.getClass().getSimpleName()); return false; } finally { if (h != null) h.disconnect(); }
  }
  /** For the settings: what is connected, without ever handing the link itself back. */
  static JSONObject status(Context c) {
    JSONObject o = new JSONObject(); try { o.put("may", may(c)).put("link", Store.get(c, "dayLink") != null).put("why", Store.get(c, "dayWhy")).put("widget", Widgets.ids(c, DayWidget.class).length > 0); JSONArray a = new JSONArray(); Set<Long> u = new HashSet<Long>(use(c)); boolean out = false; for (Cal k : calendars(c)) { out |= k.outlook(); a.put(new JSONObject().put("id", "" + k.id).put("name", k.name).put("account", k.account).put("outlook", k.outlook()).put("on", u.contains(k.id))); } o.put("cals", a).put("outlook", out); } catch (Exception e) { /* then without */ } return o;
  }

  // ---- in words ----
  Ev next() { for (Ev e : timed) if (e.to > now) return e; return null; }
  static String brief(long t) { return Store.clock(t).replace(":00", ""); }
  /** The time until something, the way one says it. */
  static String span(long ms) { long m = Math.max(1, (ms + 30000) / 60000); return m < 60 ? m + " min" : m % 60 == 0 ? m / 60 + " h" : m / 60 + " h " + m % 60 + " min"; }
  String line() {
    if (!linked) return "Tap to connect your Outlook calendar"; Ev n = next(); if (n == null) return morrow != null ? (timed.isEmpty() ? "Nothing at a set time" : "All done for today") + ", tomorrow " + morrow.title + " at " + brief(morrow.from) : timed.isEmpty() ? whole.isEmpty() ? "A wide open day" : "Nothing at a set time" : "All done for today";
    int left = 0; for (Ev e : timed) if (e.to > now) left++; String more = left > 1 ? ", then " + (left - 1) + " more" : ""; return n.from <= now ? n.title + ", " + span(n.to - now) + " left" + more : n.from - now <= 95 * 60000L ? n.title + " in " + span(n.from - now) + more : n.title + " at " + brief(n.from) + more;
  }
  String words() { StringBuilder s = new StringBuilder("Today's schedule. ").append(line()); for (Ev e : timed) s.append(". ").append(e.title).append(", ").append(Store.clock(e.from)).append(" to ").append(Store.clock(e.to)); for (Ev e : whole) s.append(". All day: ").append(e.title); return s.toString(); }
}
