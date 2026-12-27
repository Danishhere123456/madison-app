package com.danish.madison;

import java.io.BufferedReader;
import java.util.ArrayList;
import java.util.Calendar;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;
import java.util.TimeZone;

/** Reads a calendar file and finds what falls on one day, repeating events, exceptions and moved meetings included. */
final class Ics {
  private static final class P { String v; Map<String, String> a = new HashMap<String, String>(); }
  private static final class E { Map<String, P> p = new HashMap<String, P>(); List<P> ex = new ArrayList<P>(), more = new ArrayList<P>(); String s(String k) { P q = p.get(k); return q == null ? null : q.v; } }

  static void read(BufferedReader r, Day d, long a, long b, Set<String> seen) throws Exception {
    List<E> all = new ArrayList<E>(); E e = null; String l, cur = null; int in = 0;
    while (true) {
      l = r.readLine(); if (l != null && l.length() > 0 && (l.charAt(0) == ' ' || l.charAt(0) == '\t')) { if (cur != null) cur += l.substring(1); continue; }
      if (cur != null) {
        if (cur.equals("BEGIN:VEVENT")) { e = new E(); in = 0; } else if (cur.equals("END:VEVENT")) { if (e != null) all.add(e); e = null; } else if (e != null) { if (cur.startsWith("BEGIN:")) in++; else if (cur.startsWith("END:")) in--; else if (in == 0) put(e, cur); }
      }
      if (l == null) break; cur = l;
    }
    // one meeting of a series that was moved or changed stands for itself, and is left out of the series
    Map<String, Set<Long>> moved = new HashMap<String, Set<Long>>(); for (E x : all) { P q = x.p.get("RECURRENCE-ID"); if (q == null) continue; String u = "" + x.s("UID"); Set<Long> s = moved.get(u); if (s == null) moved.put(u, s = new HashSet<Long>()); s.add(time(q)); }
    for (E x : all) try { one(x, d, a, b, seen, moved.get("" + x.s("UID"))); } catch (Exception bad) { /* one event that cannot be read is no reason to lose the others */ }
  }
  private static void put(E e, String l) {
    int i = 0; boolean q = false; for (; i < l.length(); i++) { char c = l.charAt(i); if (c == '"') q = !q; else if (c == ':' && !q) break; } if (i >= l.length()) return;
    P p = new P(); p.v = l.substring(i + 1); String[] h = l.substring(0, i).split(";"); for (int k = 1; k < h.length; k++) { int m = h[k].indexOf('='); if (m > 0) p.a.put(h[k].substring(0, m).toUpperCase(Locale.US), h[k].substring(m + 1).replace("\"", "")); } String n = h[0].toUpperCase(Locale.US);
    if (n.equals("EXDATE") || n.equals("RDATE")) for (String v : p.v.split(",")) { P o = new P(); o.v = v; o.a = p.a; (n.equals("EXDATE") ? e.ex : e.more).add(o); } else if (!e.p.containsKey(n)) e.p.put(n, p);
  }
  private static boolean day(P p) { return p != null && ("DATE".equals(p.a.get("VALUE")) || p.v.length() == 8); }
  static TimeZone zone(String s) {
    if (s == null) return Store.MADISON; String[][] w = {{"central standard time", "America/Chicago"}, {"eastern standard time", "America/New_York"}, {"mountain standard time", "America/Denver"}, {"pacific standard time", "America/Los_Angeles"}, {"pakistan standard time", "Asia/Karachi"}, {"gmt standard time", "Europe/London"}, {"w. europe standard time", "Europe/Berlin"}, {"romance standard time", "Europe/Paris"}, {"india standard time", "Asia/Kolkata"}, {"arabian standard time", "Asia/Dubai"}, {"us mountain standard time", "America/Phoenix"}, {"china standard time", "Asia/Shanghai"}, {"tokyo standard time", "Asia/Tokyo"}, {"utc", "UTC"}};
    String l = s.toLowerCase(Locale.US); for (String[] k : w) if (l.equals(k[0])) return TimeZone.getTimeZone(k[1]); TimeZone z = TimeZone.getTimeZone(s); if (!z.getID().equals("GMT") || s.equals("GMT")) return z; if (l.contains("central time") || l.contains("chicago")) return Store.MADISON; if (l.contains("eastern time")) return TimeZone.getTimeZone("America/New_York"); return Store.MADISON;
  }
  private static TimeZone zone(P p) { return p.v.endsWith("Z") ? TimeZone.getTimeZone("UTC") : zone(p.a.get("TZID")); }
  static Calendar cal(P p) { String v = p.v.trim(); Calendar k = Calendar.getInstance(zone(p)); k.clear(); boolean t = v.length() >= 15; k.set(num(v, 0, 4), num(v, 4, 6) - 1, num(v, 6, 8), t ? num(v, 9, 11) : 0, t ? num(v, 11, 13) : 0, t ? num(v, 13, 15) : 0); return k; }
  private static int num(String s, int a, int b) { return Integer.parseInt(s.substring(a, b)); }
  static long time(P p) { return cal(p).getTimeInMillis(); }
  private static long length(String s) { long t = 0; int n = 0; for (char c : s.toCharArray()) if (Character.isDigit(c)) n = n * 10 + c - '0'; else { t += n * (c == 'W' ? 604800000L : c == 'D' ? 86400000L : c == 'H' ? 3600000L : c == 'M' ? 60000L : c == 'S' ? 1000L : 0); n = 0; } return t; }
  static String text(String s) { return s == null ? "" : s.replace("\\n", " ").replace("\\N", " ").replace("\\,", ",").replace("\\;", ";").replace("\\\\", "\\").trim(); }

  private static void one(E x, Day d, long a, long b, Set<String> seen, Set<Long> moved) {
    P st = x.p.get("DTSTART"); if (st == null || "CANCELLED".equals(x.s("STATUS"))) return; String busy = x.s("X-MICROSOFT-CDO-BUSYSTATUS"), title = text(x.s("SUMMARY")); if (title.startsWith("Canceled:") || title.startsWith("Cancelled:")) return; boolean all = day(st); Calendar s = cal(st); long t = s.getTimeInMillis(), len = x.p.containsKey("DTEND") ? time(x.p.get("DTEND")) - t : x.s("DURATION") != null ? length(x.s("DURATION")) : all ? 86400000L : 0;
    // days are days whatever the clocks do: all-day things are counted in Madison's own days
    String rule = x.s("RRULE"); boolean rec = x.p.containsKey("RECURRENCE-ID");
    if (rule == null || rec) { hit(x, d, a, b, t, len, all, title, busy, seen); for (P m : x.more) hit(x, d, a, b, time(m), len, all, title, busy, seen); return; }
    Set<Long> out = new HashSet<Long>(); Set<String> outDay = new HashSet<String>(); for (P p : x.ex) { if (day(p) && !all) outDay.add(p.v.trim().substring(0, 8)); else out.add(time(p)); } if (moved != null) out.addAll(moved);
    for (long o : days(s, rule, a - len - 86400000L, b, all)) { Calendar k = Calendar.getInstance(s.getTimeZone()); k.setTimeInMillis(o); String ymd = String.format(Locale.US, "%04d%02d%02d", k.get(Calendar.YEAR), k.get(Calendar.MONTH) + 1, k.get(Calendar.DAY_OF_MONTH)); if (!out.contains(o) && !outDay.contains(ymd)) hit(x, d, a, b, o, len, all, title, busy, seen); }
    for (P m : x.more) hit(x, d, a, b, time(m), len, all, title, busy, seen);
  }
  private static void hit(E x, Day d, long a, long b, long t, long len, boolean all, String title, String busy, Set<String> seen) {
    if (t >= b || t + Math.max(len, 1) <= a) return; Day.Ev e = new Day.Ev(); e.title = title; e.place = text(x.s("LOCATION")); e.from = t; e.to = t + len; e.all = all || len >= 23 * 3600000L; e.maybe = "TENTATIVE".equals(busy); Day.add(d, e, seen);
  }
  /** The times a repeating event begins, from lo up to hi. */
  static List<Long> days(Calendar s, String rule, long lo, long hi, boolean all) {
    Map<String, String> r = new HashMap<String, String>(); for (String q : rule.toUpperCase(Locale.US).split(";")) { int i = q.indexOf('='); if (i > 0) r.put(q.substring(0, i), q.substring(i + 1)); } List<Long> l = new ArrayList<Long>(); String f = r.get("FREQ"); if (f == null) return l;
    int step = r.containsKey("INTERVAL") ? Math.max(1, Integer.parseInt(r.get("INTERVAL"))) : 1, left = r.containsKey("COUNT") ? Integer.parseInt(r.get("COUNT")) : Integer.MAX_VALUE; long end = Long.MAX_VALUE; if (r.containsKey("UNTIL")) { P p = new P(); p.v = r.get("UNTIL"); if (!p.v.endsWith("Z")) p.a.put("TZID", s.getTimeZone().getID()); Calendar u = cal(p); end = u.getTimeInMillis() + (p.v.length() == 8 ? 86399999L : 0); }
    String[] by = r.containsKey("BYDAY") ? r.get("BYDAY").split(",") : null; String md = r.get("BYMONTHDAY"), mo = r.get("BYMONTH"), pos = r.get("BYSETPOS"); String N = "SUMOTUWETHFRSA"; int first = r.containsKey("WKST") ? N.indexOf(r.get("WKST")) / 2 : 1; long t0 = s.getTimeInMillis(); Calendar k = (Calendar) s.clone();
    for (int turn = 0; turn < 6000 && left > 0; turn++) {
      List<Long> set = new ArrayList<Long>(); Calendar c = (Calendar) s.clone();
      if (f.equals("DAILY")) { c.add(Calendar.DAY_OF_MONTH, turn * step); if (by == null || has(by, N, c)) if (mo == null || in(mo, c.get(Calendar.MONTH) + 1)) set.add(c.getTimeInMillis()); if (c.getTimeInMillis() > Math.min(hi, end)) break; }
      else if (f.equals("WEEKLY")) { int off = (s.get(Calendar.DAY_OF_WEEK) - 1 - first + 7) % 7; c.add(Calendar.DAY_OF_MONTH, turn * 7 * step - off); if (c.getTimeInMillis() > Math.min(hi, end)) break; for (int i = 0; i < 7; i++) { Calendar q = (Calendar) c.clone(); q.add(Calendar.DAY_OF_MONTH, i); if (by == null ? q.get(Calendar.DAY_OF_WEEK) == s.get(Calendar.DAY_OF_WEEK) : has(by, N, q)) set.add(q.getTimeInMillis()); } }
      else if (f.equals("MONTHLY") || f.equals("YEARLY")) {
        c.set(Calendar.DAY_OF_MONTH, 1); c.add(f.equals("MONTHLY") ? Calendar.MONTH : Calendar.YEAR, turn * step); if (f.equals("YEARLY") && mo != null) c.set(Calendar.MONTH, Integer.parseInt(mo.split(",")[0]) - 1); if (c.getTimeInMillis() > Math.min(hi, end)) break; int top = c.getActualMaximum(Calendar.DAY_OF_MONTH);
        if (by != null) { for (int i = 1; i <= top; i++) { Calendar q = (Calendar) c.clone(); q.set(Calendar.DAY_OF_MONTH, i); for (String b : by) { String w = b.substring(b.length() - 2); if (q.get(Calendar.DAY_OF_WEEK) - 1 != N.indexOf(w) / 2) continue; int n = b.length() > 2 ? Integer.parseInt(b.substring(0, b.length() - 2)) : 0; if (n == 0 || n > 0 && (i - 1) / 7 + 1 == n || n < 0 && (top - i) / 7 + 1 == -n) set.add(q.getTimeInMillis()); } } if (pos != null && !set.isEmpty()) { int n = Integer.parseInt(pos.split(",")[0]), i = n > 0 ? n - 1 : set.size() + n; List<Long> o = new ArrayList<Long>(); if (i >= 0 && i < set.size()) o.add(set.get(i)); set = o; } }
        else for (String m : (md != null ? md : "" + s.get(Calendar.DAY_OF_MONTH)).split(",")) { int n = Integer.parseInt(m); if (n < 0) n = top + 1 + n; if (n >= 1 && n <= top) { Calendar q = (Calendar) c.clone(); q.set(Calendar.DAY_OF_MONTH, n); set.add(q.getTimeInMillis()); } }
      } else return l;
      java.util.Collections.sort(set); for (long t : set) { if (t < t0) continue; if (t > end || left <= 0) return l; left--; if (t >= lo && t < hi) l.add(t); if (t >= hi) return l; }
    }
    return l;
  }
  private static boolean has(String[] by, String N, Calendar c) { for (String b : by) if (N.indexOf(b.substring(b.length() - 2)) / 2 == c.get(Calendar.DAY_OF_WEEK) - 1) return true; return false; }
  private static boolean in(String l, int n) { for (String s : l.split(",")) if (Integer.parseInt(s) == n) return true; return false; }
}
