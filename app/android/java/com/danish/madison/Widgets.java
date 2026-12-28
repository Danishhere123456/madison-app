package com.danish.madison;

import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.graphics.Point;
import android.graphics.Typeface;
import android.net.Uri;
import android.os.Bundle;
import android.util.DisplayMetrics;
import android.view.Display;
import android.view.View;
import android.view.WindowManager;
import android.widget.RemoteViews;
import java.util.ArrayList;
import java.util.Calendar;
import java.util.List;
import org.json.JSONArray;
import org.json.JSONObject;

/** Everything on the home screen: the view, today's schedule and the task list. */
final class Widgets {
  static final int NOW = PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE;
  static final int[] P = {R.id.p0, R.id.p1, R.id.p2, R.id.p3, R.id.p4}, RI = {R.id.r0, R.id.r1, R.id.r2, R.id.r3, R.id.r4}, KI = {R.id.k0, R.id.k1, R.id.k2, R.id.k3, R.id.k4}, WI = {R.id.w0, R.id.w1, R.id.w2, R.id.w3, R.id.w4};
  static final int[] EM = {R.drawable.em_fajr, R.drawable.em_dhuhr, R.drawable.em_asr, R.drawable.em_maghrib, R.drawable.em_isha};
  static long lastPaint, lastFresh; static final java.util.Set<Integer> seen = new java.util.HashSet<Integer>();

  static int[] ids(Context c, Class<?> k) { try { return AppWidgetManager.getInstance(c).getAppWidgetIds(new ComponentName(c, k)); } catch (Exception e) { return new int[0]; } }
  static boolean any(Context c) { return ids(c, ViewWidget.class).length + ids(c, LongWidget.class).length + ids(c, LeftWidget.class).length + ids(c, RightWidget.class).length + ids(c, TaskWidget.class).length + ids(c, DayWidget.class).length > 0; }
  static float density(Context c) { return c.getResources().getDisplayMetrics().density; }
  static Point screen(Context c) { Point p = new Point(); Display d = ((WindowManager) c.getSystemService(Context.WINDOW_SERVICE)).getDefaultDisplay(); d.getRealSize(p); return p.x > p.y ? new Point(p.y, p.x) : p; }
  /** Width and height in dp, as the home screen shows it upright. */
  static int[] size(Context c, int id, int w0, int h0) { Bundle o = AppWidgetManager.getInstance(c).getAppWidgetOptions(id); int w = o.getInt(AppWidgetManager.OPTION_APPWIDGET_MIN_WIDTH), h = o.getInt(AppWidgetManager.OPTION_APPWIDGET_MAX_HEIGHT); return new int[] {w > 60 ? w : w0, h > 60 ? h : h0}; }
  /** How much of the picture stays hidden between the two halves: none, it is cut straight down the middle, unless you set some. */
  static int gap(Context c) { return Math.max(0, Store.obj(c, "madSet").optInt("gap", 0)); }
  /** How round the home screen's widgets are. */
  static float round(Context c) { int id = android.content.res.Resources.getSystem().getIdentifier("system_app_widget_background_radius", "dimen", "android"); float r = id != 0 ? c.getResources().getDimension(id) : 22 * density(c); return Math.min(r, most(c)); }
  private static float most = -1;
  /** Home screens round every other widget themselves, usually by 16 at most, so the outer corners of the two halves follow the same limit. */
  private static float most(Context c) {
    if (most >= 0) return most; float m = 16 * density(c);
    try { android.content.pm.ResolveInfo h = c.getPackageManager().resolveActivity(new android.content.Intent(android.content.Intent.ACTION_MAIN).addCategory(android.content.Intent.CATEGORY_HOME), android.content.pm.PackageManager.MATCH_DEFAULT_ONLY); android.content.res.Resources q = c.getPackageManager().getResourcesForApplication(h.activityInfo.packageName); int id = q.getIdentifier("enforced_rounded_corner_max_radius", "dimen", h.activityInfo.packageName); if (id != 0) m = q.getDimension(id); } catch (Exception e) { /* the usual limit */ }
    return most = m;
  }

  static boolean tall(int w, int h, boolean pano) { return !pano && w < h * 1.45f; }
  /** Letter sizes that fill a widget of this size: clock, date, am and pm, place; the room the words take, across and down; then the temperatures, what they feel like, how far the clocks step down for that, whether the short words have to do, and where the prayer label under it all ends. */
  static float[] fit(int w, int h, boolean pano) {
    float s = tall(w, h, pano) ? Math.min((w - 34) / 6.5f, (.40f * h - 38) / 1.17f) : Math.min((.62f * w - 14) / 6.4f, (.42f * h - 36) / 1.17f); s = Math.max(22, Math.min(52, s));
    float day = Math.max(12, Math.min(17, s * .42f)), low = Math.max(10.5f, Math.min(14, s * .38f)); float left = 24 + 6.4f * s, end = tall(w, h, pano) ? 18 : 14, a = Math.max(10, Math.min(day, (w - 2 * end - day * 11.4f - 10) / 6.4f)), room = w - left - end - 4, b = Math.max(10.5f, a * .82f), down = 0, brief = 0;
    if (room < b * 7.7f) { if (room >= 10.5f * 7.7f) b = room / 7.7f; else if (room >= 10.5f * 5.7f) { brief = 1; b = Math.min(b, room / 5.7f); } else down = Math.round(b * 1.2f + 1); }
    if (!tall(w, h, pano)) { down = 0; room = w - 28 - 10 - 25; a = Math.min(day, (room - day * 11.4f) / 12.6f); if (a < 11) { day = Math.max(12, Math.min(day, (room - 11 * 12.6f) / 11.4f)); a = (room - day * 11.4f) / 12.6f; } brief = a < 10.2f ? 1 : 0; a = Math.max(10, brief > 0 ? (room - day * 11.4f) / 10.8f : a); b = a * .94f; }
    return new float[] {s, day, s * .36f, low, left, 26 + day * 1.2f + s * 1.17f + low * 1.2f + down, a, b, down, brief, 26 + day * 1.2f + s * 1.17f + low * 1.2f + down + (tall(w, h, pano) ? 43 : 14)};
  }

  // ---- the live picture ----
  static final Class<?>[] VIEWS = {LongWidget.class, ViewWidget.class, LeftWidget.class}; private static final Object FILM = new Object();
  /** The widget the film plays in: the one it already plays in, else the first there is. 0: there is none. */
  static int main(Context c) { int was = Store.p(c).getInt("filmId", 0), first = 0; for (Class<?> k : VIEWS) for (int id : ids(c, k)) { if (id == was) return id; if (first == 0) first = id; } if (first != 0) Store.p(c).edit().putInt("filmId", first).apply(); return first; }
  /** That widget and its size in pixels, or null. */
  static int[] stage(Context c) {
    int id = main(c); if (id == 0) return null; int[] s = size(c, id, 344, kind(c, id) == LongWidget.class ? 400 : 172); float d = density(c); int w = Math.round(s[0] * d), h = Math.round(s[1] * d); JSONObject o = Store.obj(c, "filmBox");
    if (o.optInt("id") == id && Math.abs(o.optInt("w") - w) < w * .12f && Math.abs(o.optInt("h") - h) < h * .12f) { w = o.optInt("w"); h = o.optInt("h"); } return new int[] {id, w, h};
  }
  /** What the widget really measures, learned from a touch: then every point of the picture is a point of the screen. */
  static void exact(Context c, int id, android.graphics.Rect r) { JSONObject o = Store.obj(c, "filmBox"); if (o.optInt("id") == id && Math.abs(o.optInt("w") - r.width()) < 2 && Math.abs(o.optInt("h") - r.height()) < 2) return; try { Store.set(c, "filmBox", new JSONObject().put("id", id).put("w", r.width()).put("h", r.height()).toString()); } catch (Exception e) { return; } Web.MAIN.postDelayed(new Runnable() { public void run() { Wall.fit(); } }, 5200); }
  static Class<?> kind(Context c, int id) { for (Class<?> k : new Class<?>[] {ViewWidget.class, LongWidget.class, LeftWidget.class, RightWidget.class, TaskWidget.class, DayWidget.class}) for (int i : ids(c, k)) if (i == id) return k; return ViewWidget.class; }
  /** Does this widget do without the painter? The lists and the schedule draw themselves; the view does when the live scene plays in it, or behind the whole screen. */
  static boolean clear(Context c, int id) { Class<?> k = kind(c, id); if (k == TaskWidget.class || k == RightWidget.class || k == DayWidget.class) return true; if (!Wall.live(c)) return false; return !Wall.framed(c) || id == main(c) && (still != null || kept(c).exists()); }
  private static java.io.File kept(Context c) { return new java.io.File(c.getFilesDir(), "film.jpg"); }
  private static Bitmap still; private static final java.util.Map<Integer, Integer> lay = new java.util.HashMap<Integer, Integer>();
  /** The next picture of the film. False if this widget is gone. */
  static boolean film(Context c, int id, Bitmap b) {
    synchronized (FILM) {
      if (still == null || !lay.containsKey(id)) { if (id != main(c)) return false; still = b; lay.remove(id); glass(c); return lay.containsKey(id); }
      still = b; RemoteViews v = new RemoteViews(c.getPackageName(), lay.get(id)); v.setImageViewBitmap(R.id.base, b); Beat.with(v); AppWidgetManager.getInstance(c).partiallyUpdateAppWidget(id, v); return true;
    }
  }
  /** Keep the last picture for the time when nothing plays. */
  static void keep(Context c, Bitmap b) throws Exception { java.io.File t = new java.io.File(c.getFilesDir(), "film.tmp"); java.io.FileOutputStream o = new java.io.FileOutputStream(t); synchronized (FILM) { b.compress(Bitmap.CompressFormat.JPEG, 90, o); } o.close(); t.renameTo(kept(c)); }
  /** Bring the live ones and the task list up to date. They need no painting, so this is quick. */
  static void glass(Context c) {
    synchronized (FILM) {
      boolean live = Wall.live(c), fr = Wall.framed(c); spare(c); AppWidgetManager m = AppWidgetManager.getInstance(c); boolean dark = "dark".equals(Store.get(c, "wallInk")), other = false; JSONObject o = new JSONObject(); try { o.put("temps", new JSONArray(Store.get(c, "wallTemps"))); } catch (Exception e) { /* without */ }
      for (Class<?> k : new Class<?>[] {LongWidget.class, ViewWidget.class, LeftWidget.class, TaskWidget.class}) for (int id : ids(c, k)) try {
        boolean tasks = k == TaskWidget.class; if (!tasks && !live) continue; if (!clear(c, id)) { other = true; continue; }
        int[] s = size(c, id, 344, tasks ? 260 : 172); RemoteViews v = tasks ? tasks(c, id, s[1]) : view(c, id, s[0], s[1], dark, false, false, o); v.removeAllViews(R.id.box);
        if (tasks) { v.setViewVisibility(R.id.base, View.GONE); int p = (int) (3 * density(c)); v.setViewPadding(R.id.keep, p, p, p, p); }
        else { if (fr && still == null) { Bitmap b = android.graphics.BitmapFactory.decodeFile(kept(c).getPath()); if (b != null) still = Engine.round(b, round(c)); } boolean pic = fr && still != null; if (pic) v.setImageViewBitmap(R.id.base, still); v.setViewVisibility(R.id.base, pic ? View.VISIBLE : View.GONE); v.setViewVisibility(R.id.say, View.GONE); v.removeAllViews(R.id.fx); v.removeAllViews(R.id.zones); feel(c, v, id); }
        m.updateAppWidget(id, v); if (!tasks) lay.put(id, layout(s[0], s[1], dark)); seen.add(id); if (tasks) m.notifyAppWidgetViewDataChanged(id, R.id.list);
      } catch (Exception e) { Store.note(c, "a live widget", e); }
      if (other && System.currentTimeMillis() - lastPaint > Tick.PAINT) paint(c, false, null);
    }
  }
  static int layout(int w, int h, boolean dark) { boolean t = tall(w, h, false); return t ? dark ? R.layout.view_tall_d : R.layout.view_tall_l : dark ? R.layout.view_wide_d : R.layout.view_wide_l; }
  /** The right half of the old two-page view: the city lives on one page now. */
  private static void spare(Context c) { try { for (int id : ids(c, RightWidget.class)) { RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.spare); v.setOnClickPendingIntent(R.id.root, open(c, false)); AppWidgetManager.getInstance(c).updateAppWidget(id, v); } } catch (Exception e) { Store.note(c, "the right half", e); } }
  /** A touch anywhere on the live picture. Android adds where on the screen the widget is, and the scene feels the finger itself. Where it cannot, the picture is laid out in squares instead. */
  private static void feel(Context c, RemoteViews v, int id) {
    if (!Store.p(c).getBoolean("deaf", false)) { RemoteViews z = new RemoteViews(c.getPackageName(), R.layout.zone); z.setViewPadding(R.id.pad, 0, 0, 0, 0); z.setOnClickPendingIntent(R.id.hit, find(c, id, -1, -1, 0)); v.addView(R.id.zones, z); return; }
    int[] q = stage(c); if (q == null) return; int nx = 7, ny = 6; for (int i = 0; i < nx; i++) for (int j = 0; j < ny; j++) { RemoteViews z = new RemoteViews(c.getPackageName(), R.layout.zone); z.setViewPadding(R.id.pad, q[1] * i / nx, q[2] * j / ny, q[1] - q[1] * (i + 1) / nx, q[2] - q[2] * (j + 1) / ny); z.setOnClickPendingIntent(R.id.hit, find(c, id, (i + .5f) / nx, (j + .5f) / ny, 1 + i * ny + j)); v.addView(R.id.zones, z); }
  }
  private static PendingIntent find(Context c, int id, float x, float y, int n) { return PendingIntent.getBroadcast(c, 0, new Intent(c, Act.class).setAction("glass").setData(Uri.parse("madison://glass/" + id + "/" + n)).putExtra("w", id).putExtra("gx", x).putExtra("gy", y), PendingIntent.FLAG_UPDATE_CURRENT | (android.os.Build.VERSION.SDK_INT >= 31 ? 1 << 25 : 0)); }
  /** Once a minute while the home screen is in sight: what the clock changes. */
  static void minute(Context c) { overlays(c); DayWidget.all(c); }

  /** Does any widget show a painted picture, and not the live one? Only those need the painter. */
  static boolean painted(Context c) { for (Class<?> k : VIEWS) for (int id : ids(c, k)) if (!clear(c, id)) return true; return false; }

  // ---- asking for pictures ----
  static Engine.Job job(Context c, String kind, int[] widgets, int w, int h, boolean pano) {
    Engine.Job j = new Engine.Job(); j.kind = kind; j.widgets = widgets; j.h = h; j.pano = pano; j.gap = pano ? gap(c) : 0; j.w = pano ? 2 * w + j.gap : w; j.d = Math.min(3f, density(c)); if ("view".equals(kind)) { float[] f = fit(w, h, pano); j.left = f[4]; j.clear = f[10]; }
    // Android lets a widget hold one and a half screens of pictures: stay well inside that
    Point s = screen(c); double room = 6.0 * s.x * s.y * .62, one = (pano ? 4.0 : 2.0) * w * h * j.d * j.d; if (one * 2 > room) { float k = (float) Math.sqrt(room / (one * 2)); j.d *= k; one = room / 2; } j.frames = (int) Math.max(2, Math.min(4, room / one));
    // the view: one sharp picture, and the rest of the room goes to the moving lake, two seconds and more of it
    if ("view".equals(kind)) { j.frames = 1; double more = 6.0 * s.x * s.y * .86 - one, strip = one / 4 / (pano ? 2 : 1); int n = (int) (more / strip); if (n < 24) { j.soft = (float) Math.max(.66, Math.sqrt(n / 24.0)); n = (int) (more / (strip * j.soft * j.soft)); } j.lakes = Math.max(0, Math.min(26, n)); if (j.lakes < 8) j.lakes = 0; }
    return j;
  }
  static List<Engine.Job> jobs(Context c) {
    List<Engine.Job> l = new ArrayList<Engine.Job>();
    for (int id : ids(c, ViewWidget.class)) if (!clear(c, id)) { int[] s = size(c, id, 344, 172); l.add(job(c, "view", new int[] {id}, s[0], s[1], false)); }
    for (int id : ids(c, LongWidget.class)) if (!clear(c, id)) { int[] s = size(c, id, 344, 400); l.add(job(c, "view", new int[] {id}, s[0], s[1], false)); }
    for (int id : ids(c, LeftWidget.class)) if (!clear(c, id)) { int[] s = size(c, id, 344, 172); l.add(job(c, "view", new int[] {id}, s[0], s[1], false)); }
    return l;
  }
  /** Paint them all again. fresh: ask the weather, the sky and the prayer times again first. */
  static void paint(Context c, boolean fresh, Runnable then) { paint(c, fresh, null, then); }
  /** only: just the pictures these widgets show, or null for all of them. */
  static void paint(final Context c, final boolean fresh, final int[] only, final Runnable then) {
    Web.MAIN.post(new Runnable() { public void run() {
      List<Engine.Job> l = jobs(c); if (only != null) for (int k = l.size() - 1; k >= 0; k--) { boolean mine = false; for (int a : l.get(k).widgets) for (int b : only) mine |= a == b; if (!mine) l.remove(k); }
      if (l.isEmpty()) { Engine.Job d = new Engine.Job(); d.kind = "data"; d.w = 100; d.h = 60; d.d = 1; d.frames = 0; l.add(d); if (!fresh || Wall.live(c) && (Wall.seen() || lastFresh > System.currentTimeMillis() - 3300000)) { if (then != null) then.run(); return; } }
      lastPaint = System.currentTimeMillis(); if (fresh) lastFresh = lastPaint; l.get(0).fresh = fresh; final int[] left = {l.size()};
      for (Engine.Job j : l) { if (then != null) j.then.add(new Runnable() { public void run() { if (--left[0] == 0) then.run(); } }); Engine.ask(c, j); }
    } });
  }
  static void lively(final Context c, final String kind, final int widget, final float x, final float y, final int star, final boolean grow, final Runnable then) {
    Web.MAIN.post(new Runnable() { public void run() {
      boolean any = false; final int[] left = {0}; List<Engine.Job> l = new ArrayList<Engine.Job>();
      for (Engine.Job j : jobs(c)) { if (!j.kind.equals(kind)) continue; int at = -1; for (int i = 0; i < j.widgets.length; i++) if (j.widgets[i] == widget) at = i; if (widget != 0 && at < 0) continue;
        if (x >= 0) { j.x = x; if (j.pano) { float w = (j.w - j.gap) / 2f; j.x = (x * w + (right(c, widget) ? w + j.gap : 0)) / j.w; } j.y = y; } j.star = star; j.grow = grow; j.frames = Math.min(j.frames, 2); l.add(j); }
      left[0] = l.size(); if (l.isEmpty() && then != null) then.run();
      for (Engine.Job j : l) { if (then != null) j.then.add(new Runnable() { public void run() { if (--left[0] == 0) then.run(); } }); Engine.ask(c, j); }
    } });
  }
  static boolean right(Context c, int id) { for (int i : ids(c, RightWidget.class)) if (i == id) return true; return false; }

  // ---- putting them on the home screen ----
  static void show(Context c, Engine.Job j, boolean act) {
    AppWidgetManager m = AppWidgetManager.getInstance(c); List<Bitmap> pics; synchronized (j) { pics = new ArrayList<Bitmap>(act ? j.act : j.loop); } if (pics.isEmpty()) return;
    JSONObject out = new JSONObject(); String key = "out" + j.kind + j.pano; try { if (j.out != null) { out = new JSONObject(j.out); String keep = new JSONObject().put("ink", out.optString("ink")).put("parts", out.opt("parts")).put("temps", out.opt("temps")).toString(); Store.set(c, key, keep); Store.set(c, key + j.w + "x" + j.h, keep); } else { out = Store.obj(c, key + j.w + "x" + j.h); if (!out.has("ink")) out = Store.obj(c, key); } } catch (Exception e) { Store.note(c, "reading the picture's notes", e); }
    boolean dark = "dark".equals(out.optString("ink"));
    if (j.widgets.length > 0 && clear(c, j.widgets[0])) { glass(c); return; } // the live scene came in the meantime
    for (int id : j.widgets) {
      boolean rt = j.pano && right(c, id); int page = j.pano ? (j.w - j.gap) / 2 : j.w; List<Bitmap> l = pics;
      if (j.pano) { l = new ArrayList<Bitmap>(); for (Bitmap b : pics) { int w = Math.round(b.getWidth() * (float) page / j.w); l.add(Engine.cut(b, rt ? b.getWidth() - w : 0, w, rt, round(c) / density(c) * w / page)); } }
      RemoteViews v = "tasks".equals(j.kind) ? tasks(c, id, j.h) : view(c, id, page, j.h, dark, j.pano, rt, out); pictures(c, v, l, act); if (!act && !"tasks".equals(j.kind)) moving(c, v, j, rt, page, tall(page, j.h, j.pano), out.optJSONObject("air"));
      if (!"tasks".equals(j.kind)) { try { zones(c, v, id, page, j.h, rt ? page + j.gap : 0, out.optJSONObject("parts")); } catch (Exception e) { Store.note(c, "touch areas", e); } JSONArray say = act ? null : out.optJSONArray("say"); if (say != null && j.x >= 0 && (!j.pano || rt == j.x > .5f)) bubble(c, v, id, say, rt); }
      m.updateAppWidget(id, v); seen.add(id); if ("tasks".equals(j.kind)) m.notifyAppWidgetViewDataChanged(id, R.id.list);
    }
  }
  /** A still one underneath, and over it a slow dissolve through the others, so the water and the lights never stand still. */
  private static void pictures(Context c, RemoteViews v, List<Bitmap> l, boolean act) {
    String p = c.getPackageName(); v.setViewVisibility(R.id.base, View.VISIBLE); v.setImageViewBitmap(R.id.base, l.get(act ? l.size() - 1 : 0)); v.removeAllViews(R.id.box); RemoteViews f = new RemoteViews(p, act ? R.layout.flip_act : R.layout.flip_loop);
    for (Bitmap b : l) { RemoteViews q = new RemoteViews(p, R.layout.frame); q.setImageViewBitmap(R.id.pic, b); f.addView(R.id.flip, q); }
    if (act) for (int i = 0; i < 30; i++) { RemoteViews q = new RemoteViews(p, R.layout.frame); q.setImageViewBitmap(R.id.pic, l.get(l.size() - 1)); f.addView(R.id.flip, q); }
    if (l.size() > 1) v.addView(R.id.box, f);
  }
  static final int[] UP = {R.id.u64, R.id.u32, R.id.u16, R.id.u8, R.id.u4, R.id.u2, R.id.u1}, DOWN = {R.id.d64, R.id.d32, R.id.d16, R.id.d8, R.id.d4, R.id.d2, R.id.d1};
  /** What keeps moving by itself: the lake as a short film that runs round and round, and over it the weather, the birds or the stars. */
  private static void moving(Context c, RemoteViews v, Engine.Job j, boolean rt, int page, boolean tall, JSONObject air) {
    String p = c.getPackageName(); List<Bitmap> l; synchronized (j) { l = new ArrayList<Bitmap>(j.lake); }
    if (l.size() >= 6) {
      RemoteViews f = new RemoteViews(p, R.layout.flip_lake); int up = Math.max(0, Math.min(96, j.row)), down = 96 - up; for (int i = 0; i < 7; i++) { f.setViewVisibility(UP[i], (up & 64 >> i) != 0 ? View.INVISIBLE : View.GONE); f.setViewVisibility(DOWN[i], (down & 64 >> i) != 0 ? View.INVISIBLE : View.GONE); }
      for (Bitmap b : l) { if (j.pano) { int w = Math.round(b.getWidth() * (float) page / j.w); b = Bitmap.createBitmap(b, rt ? b.getWidth() - w : 0, 0, w, b.getHeight()); } RemoteViews q = new RemoteViews(p, R.layout.frame); q.setImageViewBitmap(R.id.pic, b); f.addView(R.id.flip, q); }
      v.addView(R.id.box, f);
    }
    v.removeAllViews(R.id.fx); if (air == null) return; String k = air.optString("falls"); boolean day = air.optInt("day") == 1, lots = air.optDouble("n") > .5;
    int one = "snow".equals(k) ? lots ? tall ? R.layout.fx_snow2_t : R.layout.fx_snow2_w : tall ? R.layout.fx_snow_t : R.layout.fx_snow_w : "rain".equals(k) ? lots ? tall ? R.layout.fx_rain2_t : R.layout.fx_rain2_w : tall ? R.layout.fx_rain_t : R.layout.fx_rain_w : "fall".equals(k) ? tall ? R.layout.fx_leaf_t : R.layout.fx_leaf_w : "spring".equals(k) ? tall ? R.layout.fx_petal_t : R.layout.fx_petal_w : 0;
    if (one != 0) v.addView(R.id.fx, new RemoteViews(p, one)); if (day && !"rain".equals(k) && !"snow".equals(k) && (!j.pano || rt)) v.addView(R.id.fx, new RemoteViews(p, tall ? R.layout.fx_birds_t : R.layout.fx_birds_w)); if (!day && air.optDouble("cloud") < 75) v.addView(R.id.fx, new RemoteViews(p, tall ? R.layout.fx_stars_t : R.layout.fx_stars_w));
  }
  private static RemoteViews view(Context c, int id, int w, int h, boolean dark, boolean pano, boolean rt, JSONObject out) {
    boolean tall = tall(w, h, pano); RemoteViews v = new RemoteViews(c.getPackageName(), rt ? R.layout.view_right : pano ? dark ? R.layout.view_left_d : R.layout.view_left_l : tall ? dark ? R.layout.view_tall_d : R.layout.view_tall_l : dark ? R.layout.view_wide_d : R.layout.view_wide_l);
    if (rt) { v.setViewVisibility(R.id.say, View.GONE); return v; } over(c, v, id, w, h, pano, dark); float[] f_ = fit(w, h, pano); size(v, f_[0], R.id.t1, R.id.t2); size(v, f_[1], R.id.day); size(v, f_[2], R.id.a1, R.id.a2); size(v, f_[3], R.id.n1, R.id.n2);
    JSONArray q = out.optJSONArray("temps"); boolean warm = q != null && q.length() > 2; v.setViewVisibility(R.id.wx, warm ? View.VISIBLE : View.GONE); v.setViewPadding(R.id.clocks, 0, warm ? Math.round(f_[8] * density(c)) : 0, 0, 0);
    if (warm) { v.setTextViewText(R.id.tf, q.optString(0)); v.setTextViewText(R.id.tc, q.optString(1)); v.setTextViewText(R.id.tl, f_[9] > 0 ? q.optString(2).replace("Feels like", "Feels") : q.optString(2)); size(v, f_[6], R.id.tf, R.id.tc); size(v, f_[7], R.id.tl); }
    // the first clock and the date are those of the place the phone is in
    String[] me = Store.mine(c), two = Store.second(c); for (int i : new int[] {R.id.t1, R.id.a1, R.id.day}) v.setString(i, "setTimeZone", me[0]); for (int i : new int[] {R.id.t2, R.id.a2, R.id.n2}) v.setString(i, "setTimeZone", two[0]); v.setTextViewText(R.id.n1, me[1]);
    long now_ = System.currentTimeMillis(); boolean same = java.util.TimeZone.getTimeZone(me[0]).getOffset(now_) == java.util.TimeZone.getTimeZone(two[0]).getOffset(now_); // two places with one clock always share the day
    String f = "'" + two[1].replace("'", "''") + (same ? "'" : ",' EEEE"); v.setCharSequence(R.id.n2, "setFormat12Hour", f); v.setCharSequence(R.id.n2, "setFormat24Hour", f);
    soon(c, v, id, w, h, dark, true); PendingIntent open = open(c, false); v.setOnClickPendingIntent(R.id.head, open); v.setOnClickPendingIntent(R.id.clocks, open); return v;
  }
  private static final java.util.Map<Integer, String> drawn = new java.util.HashMap<Integer, String>();
  /** What the weather is about to do: a small moving symbol, its name and the time that is left. Nothing at all when nothing is coming. */
  private static void soon(Context c, RemoteViews v, int id, int w, int h, boolean dark, boolean anew) {
    Soon n = Soon.next(c, System.currentTimeMillis()); boolean open = Store.p(c).getBoolean("open" + id, false); v.setViewVisibility(R.id.soon, n == null || open ? View.GONE : View.VISIBLE); if (n == null) return;
    // in the tall view it stands at the right end of the prayer's row; where that row is too full, one row below
    float top = 29, d = density(c); if (tall(w, h, false)) { float[] f = fit(w, h, false); Store.Pr p = Store.now(Store.prayers(c), System.currentTimeMillis()); boolean on = p != null && !p.done; if (p == null || p.done) p = Store.next(Store.prayers(c), System.currentTimeMillis()); String q = p == null ? "" : when(c, p, on, w); float full = p == null ? 0 : 56 + Store.NAME[p.i].length() * 7.4f + q.length() * 6.3f + (on ? 28 : 0), mine = 55 + Math.max(n.brief().length() * 6f, 38); top = f[5] + (w - 14 - mine > 18 + full + 6 ? 7 : 49); } v.setViewPadding(R.id.soonbox, 0, Math.round(top * d), 0, 0); String k = n.k + dark; v.setTextViewText(R.id.sname, n.brief()); v.setTextViewText(R.id.sin, n.in(System.currentTimeMillis())); v.setContentDescription(R.id.soon, n.n + " " + n.in(System.currentTimeMillis())); v.setOnClickPendingIntent(R.id.soon, act(c, "soon", id, 0, null));
    if (anew || !k.equals(drawn.get(id))) { v.removeAllViews(R.id.spic); v.addView(R.id.spic, new RemoteViews(c.getPackageName(), Soon.pic(n.k, dark))); drawn.put(id, k); }
  }
  /** Tapped: the whole sentence, for a few seconds. */
  static void tellSoon(final Context c, final int id) { Soon n = Soon.next(c, System.currentTimeMillis()); if (n == null) return; int[] s = size(c, id, 344, 172); RemoteViews v = new RemoteViews(c.getPackageName(), lay.containsKey(id) ? lay.get(id) : layout(s[0], s[1], "dark".equals(Store.obj(c, "outviewfalse").optString("ink")))); JSONArray a = new JSONArray(); a.put(n.n + " " + n.in(System.currentTimeMillis())); a.put(n.say); bubble(c, v, id, a, false); if (!Store.p(c).getBoolean("open" + id, false) && !Store.prayers(c).isEmpty()) v.setViewVisibility(R.id.pill, View.VISIBLE); AppWidgetManager.getInstance(c).partiallyUpdateAppWidget(id, v); }
  /** When it ends or begins, in the time of the place the prayers are for, which is named when its clock differs from Madison's and there is room. */
  private static String when(Context c, Store.Pr p, boolean on, int w) { String t = on ? "until " + Store.clock(c, p.to) : "at " + Store.clock(c, p.from), f = Store.far(c); return 18 + 56 + Store.NAME[p.i].length() * 7.4f + (t.length() + f.length()) * 6.3f + (on ? 28 : 0) < w - 16 ? t + f : t; }
  /** The prayer label and, when it is open, the five to tick. */
  private static void size(RemoteViews v, float dp, int... ids) { for (int i : ids) v.setTextViewTextSize(i, android.util.TypedValue.COMPLEX_UNIT_DIP, dp); }
  private static void over(Context c, RemoteViews v, int id, int w, int h, boolean pano, boolean dark) {
    long t = System.currentTimeMillis(); List<Store.Pr> l = Store.prayers(c); boolean open = Store.p(c).getBoolean("open" + id, false); v.setViewVisibility(R.id.say, View.GONE);
    if (l.isEmpty()) { v.setViewVisibility(R.id.pill, View.GONE); v.setViewVisibility(R.id.five, View.GONE); return; } v.setViewVisibility(R.id.pill, View.VISIBLE);
    Store.Pr n = Store.now(l, t); if (n != null && n.done) n = null; Store.Pr s = n != null ? n : Store.next(l, t); if (s == null) s = l.get(0);
    v.setImageViewResource(R.id.em, EM[s.i]); v.setTextViewText(R.id.pname, Store.NAME[s.i]); v.setTextViewText(R.id.pleft, when(c, s, n != null, w)); v.setViewVisibility(R.id.pok, n != null ? View.VISIBLE : View.GONE);
    v.setOnClickPendingIntent(R.id.pill, act(c, "five", id, 0, null)); if (n != null) v.setOnClickPendingIntent(R.id.pok, act(c, "mark", id, n.i, n.day));
    v.setViewVisibility(R.id.five, open ? View.VISIBLE : View.GONE); v.setViewVisibility(R.id.pill, open ? View.GONE : View.VISIBLE); if (open) v.setViewPadding(R.id.fives, 0, Math.round(Math.max(0, Math.min(fit(w, h, pano)[5] + 4, h - (tall(w, h, pano) ? 94 : 81))) * density(c)), 0, 0); v.setOnClickPendingIntent(R.id.shut, act(c, "five", id, 0, null)); String day = Store.prayDay(l, t);
    for (Store.Pr p : l) if (p.day.equals(day)) { v.setTextViewText(WI[p.i], w < 310 ? Store.clock(c, p.from).replaceAll(" ?[ap]m", "") : Store.clock(c, p.from)); v.setViewVisibility(KI[p.i], p.done ? View.VISIBLE : View.GONE); boolean cur = n != null && n.i == p.i && n.day.equals(p.day); v.setViewVisibility(RI[p.i], p.done || cur ? View.VISIBLE : View.INVISIBLE); if (p.done || cur) v.setImageViewResource(RI[p.i], p.done ? dark ? R.drawable.done_d : R.drawable.done_l : dark ? R.drawable.now_d : R.drawable.now_l); v.setOnClickPendingIntent(P[p.i], act(c, t >= p.from ? "mark" : "none", id, p.i, p.day)); }
  }
  /** Only the label and the five, at once and without touching the picture. */
  static void overlays(Context c) {
    try {
      AppWidgetManager m = AppWidgetManager.getInstance(c); 
      for (Class<?> k : VIEWS) { boolean pano = false; for (int id : ids(c, k)) { boolean clear = clear(c, id); JSONObject o = Store.obj(c, "outview" + pano); if (!clear && !o.has("ink")) continue; boolean dark = "dark".equals(clear ? Store.get(c, "wallInk") : o.optString("ink")); int[] s = size(c, id, 344, 172); boolean tall = tall(s[0], s[1], pano); RemoteViews v = new RemoteViews(c.getPackageName(), pano ? dark ? R.layout.view_left_d : R.layout.view_left_l : tall ? dark ? R.layout.view_tall_d : R.layout.view_tall_l : dark ? R.layout.view_wide_d : R.layout.view_wide_l); if (lay.containsKey(id) && clear) { v = new RemoteViews(c.getPackageName(), lay.get(id)); dark = lay.get(id) == R.layout.view_tall_d || lay.get(id) == R.layout.view_wide_d; } over(c, v, id, s[0], s[1], pano, dark); soon(c, v, id, s[0], s[1], dark, false); m.partiallyUpdateAppWidget(id, v); } }
    } catch (Exception e) { Store.note(c, "prayer label", e); }
  }
  private static void bubble(final Context c, RemoteViews v, final int id, JSONArray say, final boolean rt) {
    android.text.SpannableString s = new android.text.SpannableString(say.optString(0) + "\n" + say.optString(1)); s.setSpan(new android.text.style.StyleSpan(Typeface.BOLD), 0, say.optString(0).length(), 0); v.setTextViewText(R.id.say, s); v.setViewVisibility(R.id.say, View.VISIBLE); if (!rt) { v.setViewVisibility(R.id.five, View.GONE); v.setViewVisibility(R.id.pill, View.GONE); }
    Web.MAIN.postDelayed(new Runnable() { public void run() { if (rt) { try { RemoteViews q = new RemoteViews(c.getPackageName(), R.layout.view_right); q.setViewVisibility(R.id.say, View.GONE); AppWidgetManager.getInstance(c).partiallyUpdateAppWidget(id, q); } catch (Exception e) { /* next refresh */ } } else overlays(c); } }, 8000);
  }
  /** Where to touch: the sky, the water and the land in squares, and over them each building, bird and thing on the shore. */
  private static void zones(Context c, RemoteViews v, int id, int w, int h, int off, JSONObject o) throws Exception {
    v.removeAllViews(R.id.zones); if (o == null) return; double wy = o.optDouble("wy", h * .6), land = o.optDouble("land", h * .8); int n = 0; double[][] rows = {{0, wy / 3}, {wy / 3, wy * 2 / 3}, {wy * 2 / 3, wy}, {land, h}}; // the lake is left alone: a touch does not move the water here
    for (double[] r : rows) if (r[1] - r[0] > 2) for (int i = 0; i < 6; i++) n = zone(c, v, id, n, w, h, i * w / 6.0, r[0], w / 6.0, r[1] - r[0]);
    JSONArray a = o.optJSONArray("parts"); for (int i = 0; a != null && i < a.length() && n < 78; i++) { JSONArray p = a.getJSONArray(i); double x = p.getDouble(1) - off, y = p.getDouble(2), pw = p.getDouble(3), ph = p.getDouble(4); if (x + pw / 2 < 0 || x + pw / 2 > w || y + ph / 2 > h) continue; n = zone(c, v, id, n, w, h, x, y, pw, ph); }
  }
  private static int zone(Context c, RemoteViews v, int id, int n, int w, int h, double x, double y, double pw, double ph) {
    float d = density(c); RemoteViews z = new RemoteViews(c.getPackageName(), R.layout.zone); int l = (int) Math.max(0, x * d), t = (int) Math.max(0, y * d), r = (int) Math.max(0, (w - x - pw) * d), b = (int) Math.max(0, (h - y - ph) * d); z.setViewPadding(R.id.pad, l, t, r, b);
    Intent i = new Intent(c, Act.class).setAction("zone").setData(Uri.parse("madison://zone/" + id + "/" + n)).putExtra("w", id).putExtra("x", (float) ((x + pw / 2) / w)).putExtra("y", (float) ((y + ph / 2) / h));
    z.setOnClickPendingIntent(R.id.hit, PendingIntent.getBroadcast(c, 0, i, NOW)); v.addView(R.id.zones, z); return n + 1;
  }
  static PendingIntent act(Context c, String what, int id, int i, String day) { return PendingIntent.getBroadcast(c, 0, new Intent(c, Act.class).setAction(what).setData(Uri.parse("madison://" + what + "/" + id + "/" + i + "/" + day)).putExtra("w", id).putExtra("i", i).putExtra("day", day), NOW); }
  static PendingIntent open(Context c, boolean tasks) { return PendingIntent.getActivity(c, tasks ? 2 : 1, new Intent(c, Main.class).setAction(tasks ? "tasks" : "view").addFlags(Intent.FLAG_ACTIVITY_NEW_TASK), NOW); }
  static PendingIntent quick(Context c, boolean mic) { return PendingIntent.getActivity(c, mic ? 4 : 3, new Intent(c, Quick.class).setAction(mic ? "mic" : "type").addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_CLEAR_TASK), NOW); }

  // ---- the list ----
  private static RemoteViews tasks(Context c, int id, int h) {
    float d = density(c); RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.tasks); v.setImageViewBitmap(R.id.greet, words(c, "Tasks", (int) (26 * d), 0xFFFFFFFF, 0)); v.setTextViewText(R.id.count, count(c)); int p = (int) (8 * d); v.setViewPadding(R.id.keep, p, p, p, (int) (h * .20 * d));
    v.setRemoteAdapter(R.id.list, new Intent(c, Rows.class).setData(Uri.parse("madison://rows/" + id))); v.setEmptyView(R.id.list, R.id.none);
    v.setPendingIntentTemplate(R.id.list, PendingIntent.getBroadcast(c, 9, new Intent(c, Act.class).setAction("task"), PendingIntent.FLAG_UPDATE_CURRENT | (android.os.Build.VERSION.SDK_INT >= 31 ? 1 << 25 : 0)));
    v.setOnClickPendingIntent(R.id.top, open(c, true)); v.setOnClickPendingIntent(R.id.mic, quick(c, true)); v.setOnClickPendingIntent(R.id.plus, quick(c, false)); return v;
  }
  static String count(Context c) { int n = Store.left(Store.tasks(c)); return n > 0 ? n + " to do" : ""; }
  /** The list has changed: show it at once. */
  static void list(Context c) {
    try { AppWidgetManager m = AppWidgetManager.getInstance(c); for (int id : ids(c, TaskWidget.class)) { RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.tasks); v.setTextViewText(R.id.count, count(c)); m.partiallyUpdateAppWidget(id, v); m.notifyAppWidgetViewDataChanged(id, R.id.list); } } catch (Exception e) { Store.note(c, "task list", e); }
  }

  private static Typeface serif;
  /** Widgets cannot use an app's own lettering, so the title of the list is drawn as a small picture. */
  static Bitmap words(Context c, String s, int h, int ink, int glow) {
    if (serif == null) try { serif = Typeface.createFromAsset(c.getAssets(), "serif.ttf"); } catch (Exception e) { serif = Typeface.SERIF; }
    Paint p = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.SUBPIXEL_TEXT_FLAG); p.setTypeface(serif); p.setTextSize(h * .88f); p.setColor(ink); if (glow != 0) p.setShadowLayer(h * .14f, 0, h * .02f, glow); int w = Math.max(1, (int) Math.ceil(p.measureText(s)) + h / 3); Bitmap b = Bitmap.createBitmap(w, h, Bitmap.Config.ARGB_8888); new Canvas(b).drawText(s, 0, h * .76f, p); return b;
  }
}
