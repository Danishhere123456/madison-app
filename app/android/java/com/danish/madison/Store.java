package com.danish.madison;

import android.content.Context;
import android.content.SharedPreferences;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.Date;
import java.util.List;
import java.util.Locale;
import java.util.TimeZone;
import org.json.JSONArray;
import org.json.JSONObject;

/** Everything that is remembered, and the small sums the widgets and alarms need. All of it stays on the phone. */
final class Store {
  static final TimeZone MADISON = TimeZone.getTimeZone("America/Chicago");
  static final String[] FIVE = {"fajr", "dhuhr", "asr", "maghrib", "isha"};
  static final String[] NAME = {"Fajr", "Dhuhr", "Asr", "Maghrib", "Isha"};

  static SharedPreferences p(Context c) { return c.getApplicationContext().getSharedPreferences("m", Context.MODE_PRIVATE); }
  static String get(Context c, String k) { return p(c).getString(k, null); }
  static void set(Context c, String k, String v) { p(c).edit().putString(k, v).apply(); }
  static JSONObject obj(Context c, String k) { try { String s = get(c, k); return s == null ? new JSONObject() : new JSONObject(s); } catch (Exception e) { return new JSONObject(); } }
  static JSONArray arr(Context c, String k) { try { String s = get(c, k); return s == null ? new JSONArray() : new JSONArray(s); } catch (Exception e) { return new JSONArray(); } }
  static boolean on(Context c, String k) { return obj(c, "madSet").optBoolean(k, true); }
  static void note(Context c, String what, Throwable e) { android.util.Log.w("Madison", what, e); set(c, "lastError", new Date() + "  " + what + ": " + e); }

  static String fmt(String f, long t) { SimpleDateFormat s = new SimpleDateFormat(f, Locale.US); s.setTimeZone(MADISON); return s.format(new Date(t)); }
  static String day(long t) { return fmt("yyyy-MM-dd", t); }
  /** The clock the prayers go by: that of the place they are for. */
  static TimeZone zone(Context c) { String z = obj(c, "planAt").optString("tz"); return z.isEmpty() ? MADISON : TimeZone.getTimeZone(z); }
  static String clock(Context c, long t) { SimpleDateFormat s = new SimpleDateFormat("h:mm a", Locale.US); s.setTimeZone(zone(c)); return s.format(new Date(t)).toLowerCase(Locale.US); }
  /** " in Madison", when the prayer times go by another clock than the first one; otherwise nothing. */
  static String far(Context c) { long t = System.currentTimeMillis(); String n = obj(c, "planAt").optString("name"); return n.isEmpty() || zone(c).getOffset(t) == TimeZone.getDefault().getOffset(t) ? "" : " in " + n; }
  /** Where the person is: the time zone of the first clock, and its name. In and around Madison the name is Madison. */
  static String[] mine(Context c) {
    TimeZone z = TimeZone.getDefault(); JSONObject p = obj(c, "place"); boolean fits = p.has("lat") && z.getID().equals(p.optString("tz")), home; long t = System.currentTimeMillis();
    if (fits) { double a = p.optDouble("lat") - 43.0731, b = (p.optDouble("lng") + 89.4012) * Math.cos(Math.toRadians(43.0731)); home = Math.hypot(a, b) * 111.2 < 30; } else home = z.getOffset(t) == MADISON.getOffset(t);
    return new String[] {z.getID(), home ? "Madison" : fits ? p.optString("name") : z.getID().substring(z.getID().lastIndexOf('/') + 1).replace('_', ' '), home ? "home" : ""};
  }
  /** The second clock: Madison for somebody who is elsewhere, the city in Pakistan for somebody in Madison. */
  static String[] second(Context c) { JSONObject s = obj(c, "madSet"); String n = mine(c)[2].isEmpty() ? s.optString("away", "Madison") : s.optString("city", "Lahore"); return new String[] {"Madison".equals(n) ? MADISON.getID() : "Asia/Karachi", n}; }
  static String today() { SimpleDateFormat s = new SimpleDateFormat("yyyy-MM-dd", Locale.US); return s.format(new Date()); }
  static String clock(long t) { return fmt("h:mm a", t).toLowerCase(Locale.US); }

  // ---- prayers ----
  /** One prayer: which one, the day it belongs to, and when it begins and ends. */
  static final class Pr { String day; int i; long from, to; boolean done; }

  static List<Pr> prayers(Context c) {
    List<Pr> l = new ArrayList<Pr>();
    try {
      JSONArray a = arr(c, "plan"); JSONObject done = obj(c, "done");
      for (int d = 0; d < a.length(); d++) {
        JSONObject o = a.getJSONObject(d); JSONArray w = o.getJSONArray("w"); JSONObject t = done.optJSONObject(o.getString("day"));
        for (int i = 0; i < 5; i++) { Pr p = new Pr(); p.day = o.getString("day"); p.i = i; p.from = w.getJSONArray(i).getLong(1); p.to = w.getJSONArray(i).getLong(2); p.done = t != null && t.has(FIVE[i]); l.add(p); }
      }
    } catch (Exception e) { note(c, "prayer times", e); }
    return l;
  }
  /** The prayer that is on now, or null in the gaps. */
  static Pr now(List<Pr> l, long t) { for (Pr p : l) if (t >= p.from && t < p.to) return p; return null; }
  static Pr next(List<Pr> l, long t) { Pr b = null; for (Pr p : l) if (p.from > t && (b == null || p.from < b.from)) b = p; return b; }
  /** The day the five ticks belong to: from one Fajr to the next. */
  static String prayDay(List<Pr> l, long t) { String d = null; for (Pr p : l) if (p.i == 0 && p.from <= t) d = p.day; return d == null ? day(t) : d; }
  static boolean mark(Context c, String day, int i, boolean toggle) {
    try {
      JSONObject all = obj(c, "done"), d = all.optJSONObject(day); if (d == null) d = new JSONObject();
      boolean was = d.has(FIVE[i]); if (was && !toggle) return true;
      if (was) d.remove(FIVE[i]); else d.put(FIVE[i], System.currentTimeMillis());
      all.put(day, d); set(c, "done", all.toString()); return !was;
    } catch (Exception e) { note(c, "marking a prayer", e); return false; }
  }

  // ---- tasks ----
  static List<JSONObject> tasks(Context c) {
    List<JSONObject> l = new ArrayList<JSONObject>(); long now = System.currentTimeMillis();
    try { JSONArray a = arr(c, "tasks"); for (int i = 0; i < a.length(); i++) { JSONObject t = a.getJSONObject(i); long d = t.optLong("done", 0); if (d == 0 || Math.abs(now - d) < SHOW) l.add(t); } } catch (Exception e) { note(c, "tasks", e); }
    Collections.sort(l, new Comparator<JSONObject>() {
      public int compare(JSONObject a, JSONObject b) {
        long x = a.optLong("done", 0), y = b.optLong("done", 0);
        int r = rank(a).compareTo(rank(b)); return r != 0 ? r : Long.compare(a.optLong("at", 0), b.optLong("at", 0));
      }
    });
    return l;
  }
  static String str(JSONObject t, String k) { return t.isNull(k) ? null : t.optString(k, null); }
  static String rank(JSONObject t) {
    String d = str(t, "due"), part = str(t, "part");
    int m = !t.isNull("time") ? t.optInt("time", 1500) : part == null ? 1500 : "morning".equals(part) ? 540 : "afternoon".equals(part) ? 840 : "evening".equals(part) ? 1080 : 1200;
    return (d == null ? "9999-99-99" : d) + String.format(Locale.US, "%05d", m);
  }
  static int left(List<JSONObject> l) { int n = 0; for (JSONObject t : l) if (t.optLong("done", 0) == 0) n++; return n; }
  /** How long a check stays to be seen before the task is gone. */
  static final long SHOW = 1000;
  /** Finished tasks are deleted, not kept. */
  static void sweep(Context c) { try { JSONArray a = arr(c, "tasks"), b = new JSONArray(); long now = System.currentTimeMillis(); for (int i = 0; i < a.length(); i++) { JSONObject t = a.getJSONObject(i); long d = t.optLong("done", 0); if (d == 0 || Math.abs(now - d) < SHOW - 150) b.put(t); } if (b.length() != a.length()) set(c, "tasks", b.toString()); } catch (Exception e) { note(c, "clearing finished tasks", e); } }
  static boolean tick(Context c, String id) {
    boolean now = false;
    try {
      JSONArray a = arr(c, "tasks");
      for (int i = 0; i < a.length(); i++) { JSONObject t = a.getJSONObject(i); if (id.equals(t.optString("id"))) { now = t.optLong("done", 0) == 0; t.put("done", now ? System.currentTimeMillis() : 0L); JSONObject n = obj(c, "doneN"); String d = day(System.currentTimeMillis()); set(c, "doneN", new JSONObject().put("day", d).put("n", Math.max(0, (d.equals(n.optString("day")) ? n.optInt("n") : 0) + (now ? 1 : -1))).toString()); } }
      set(c, "tasks", a.toString());
    } catch (Exception e) { note(c, "ticking a task", e); }
    return now;
  }
  static String due(JSONObject t) {
    try {
      String d = str(t, "due"), part = str(t, "part"); if (d == null) return "";
      TimeZone utc = TimeZone.getTimeZone("UTC"); SimpleDateFormat s = new SimpleDateFormat("yyyy-MM-dd", Locale.US); s.setTimeZone(utc);
      long a = s.parse(d).getTime(), b = s.parse(today()).getTime(); int n = (int) Math.round((a - b) / 864e5);
      SimpleDateFormat w = new SimpleDateFormat(n < 7 ? "EEEE" : "d MMM", Locale.US); w.setTimeZone(utc);
      boolean night = n == 0 && "night".equals(part); String r = n < -1 ? -n + " days late" : n == -1 ? "Yesterday" : n == 0 ? night ? "Tonight" : "Today" : n == 1 ? "Tomorrow" : w.format(new Date(a));
      if (!t.isNull("time")) { int m = t.optInt("time"); r += " " + ((m / 60 + 11) % 12 + 1) + (m % 60 == 0 ? "" : String.format(Locale.US, ":%02d", m % 60)) + (m < 720 ? " am" : " pm"); } else if (part != null && !night) r += " " + part;
      return r;
    } catch (Exception e) { return ""; }
  }
}
