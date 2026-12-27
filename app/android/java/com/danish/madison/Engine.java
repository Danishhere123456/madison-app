package com.danish.madison;

import android.content.Context;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.graphics.BitmapShader;
import android.graphics.Matrix;
import android.graphics.Path;
import android.graphics.RectF;
import android.graphics.Shader;
import android.os.SystemClock;
import android.util.Base64;
import android.view.View;
import android.webkit.JavascriptInterface;
import android.webkit.WebView;
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Iterator;
import java.util.List;
import org.json.JSONObject;

/** Paints the widgets. It keeps the app's own page, unseen, and asks it for pictures; the page draws the same scene as the full app. All on the main thread but the picture unpacking. */
final class Engine extends Web {
  /** One picture to paint: which widget it is for, how big, and what was touched. */
  static final class Job {
    static int count; final String id = "j" + (++count);
    String kind; int[] widgets = {}; int w, h; float d; int frames = 6; boolean fresh, grow, pano; float x = -1, y = -1, left, clear; int star = -1, tries; long from, at = SystemClock.elapsedRealtime(); int gap;
    final List<Bitmap> loop = new ArrayList<Bitmap>(), act = new ArrayList<Bitmap>(), lake = new ArrayList<Bitmap>(); int lakes, row; float soft = 1; String out; long actAt; boolean over; final List<Runnable> then = new ArrayList<Runnable>();
    boolean lively() { return x >= 0 || grow || star >= 0; }
  }
  private static Engine it; private static long idle;
  private final ArrayDeque<Job> line = new ArrayDeque<Job>(); private volatile Job cur; private boolean up; private int fails; private volatile long beat;

  private Engine(Context c) {
    super(c, c.getApplicationContext());
    w.measure(View.MeasureSpec.makeMeasureSpec(64, View.MeasureSpec.EXACTLY), View.MeasureSpec.makeMeasureSpec(64, View.MeasureSpec.EXACTLY)); w.layout(0, 0, 64, 64);
    matter(2); w.onResume(); w.resumeTimers(); w.loadUrl(ROOT + "engine.html");
  }
  /** How much the page's own process matters to Android: 2 while it paints, 1 while it rests, so it sleeps and wakes together with the app. Every change makes Android look at it again, which also wakes it. */
  private void matter(int n) { try { if (w != null) WebView.class.getMethod("setRendererPriorityPolicy", int.class, boolean.class).invoke(w, n, false); } catch (Exception e) { /* older phones do not put it to sleep */ } }
  private void wake() { if (w == null || gone) return; matter(0); w.onPause(); MAIN.postDelayed(new Runnable() { public void run() { if (w != null && !gone) { w.onResume(); matter(2); } } }, 60); }
  /** Listens for signs of life while a picture is being painted: after a silence the page is woken, after a long one a new page takes over. */
  private void watch(final Job j) {
    MAIN.postDelayed(new Runnable() { public void run() {
      if (cur != j || j.over) return; long quiet = SystemClock.elapsedRealtime() - beat;
      if (quiet > (j.fresh ? 22000 : 15000) && j.tries == 0) { afresh(j); return; } if (quiet > 4000) { android.util.Log.i("Madison", "waking the painter after " + quiet + " ms"); wake(); } watch(j);
    } }, 1200);
  }
  private void afresh(Job j) {
    android.util.Log.i("Madison", "a new painter takes over"); j.tries++; synchronized (j) { j.loop.clear(); j.act.clear(); j.lake.clear(); } j.actAt = 0; List<Job> rest = new ArrayList<Job>(line); line.clear(); cur = null; if (it == this) it = null; end();
    try { Engine n = new Engine(c); n.line.add(j); n.line.addAll(rest); it = n; } catch (Throwable e) { Store.note(c, "starting the painter again", e); cur = null; for (Runnable r : j.then) r.run(); for (Job q : rest) for (Runnable r : q.then) r.run(); Keep.free(); }
  }
  static boolean busy() { return it != null && (it.cur != null || !it.line.isEmpty()); }
  /** Add a picture to the line. Call from the main thread. */
  static void ask(Context c, Job j) {
    idle = SystemClock.elapsedRealtime(); Pulse.feel(c);
    try {
      if (it != null && (it.w == null || it.gone)) it = null;
      if (it == null) it = new Engine(c);
      // a full repaint already waiting for the same widgets does the same work
      if (!j.lively()) for (Job o : it.line) if (!o.lively() && o.kind.equals(j.kind) && o.pano == j.pano && java.util.Arrays.equals(o.widgets, j.widgets)) { o.fresh |= j.fresh; o.w = j.w; o.h = j.h; o.then.addAll(j.then); return; }
      if (j.lively()) { int k = 0; List<Job> rest = new ArrayList<Job>(it.line); while (k < rest.size() && rest.get(k).lively()) k++; rest.add(k, j); it.line.clear(); it.line.addAll(rest); if (it.cur != null) it.run("window.__hurry=1"); } else it.line.add(j); Keep.hold(c); it.next();
    } catch (Throwable e) { Store.note(c, "starting the painter", e); for (Runnable r : j.then) r.run(); it = null; }
  }
  private void next() {
    if (!up || cur != null) return; cur = line.poll(); if (cur == null) { matter(1); Keep.free(); rest(); return; } matter(2); beat = SystemClock.elapsedRealtime(); watch(cur);
    final Job j = cur;
    try {
      JSONObject o = new JSONObject().put("id", j.id).put("kind", j.kind).put("w", j.w).put("h", j.h).put("d", j.d).put("frames", j.frames).put("fresh", j.fresh).put("pano", j.pano).put("grow", j.grow).put("star", j.star).put("act", 12).put("left", j.left).put("clear", j.clear).put("lake", j.lakes).put("soft", j.soft); j.from = SystemClock.elapsedRealtime();
      if (j.x >= 0) o.put("x", j.x).put("y", j.y).put("at", j.at);
      run("__job(" + JSONObject.quote(o.toString()) + ")");
    } catch (Exception e) { finish(j, "asking", e); return; }
    MAIN.postDelayed(new Runnable() { public void run() { if (cur == j && !j.over) late(j); } }, j.fresh ? 50000 : 40000);
  }
  /** Out of time: show what there is. */
  private void late(Job j) { try { if (!j.loop.isEmpty() && j.out != null) { Widgets.show(c, j, false); finish(j, null, null); return; } } catch (Throwable e) { /* said below */ } finish(j, "too slow", null); }
  /** Nobody has asked for a while: hand the memory back. */
  private void rest() { MAIN.postDelayed(new Runnable() { public void run() { if (it == Engine.this && cur == null && line.isEmpty() && SystemClock.elapsedRealtime() - idle > 230000) { end(); it = null; } } }, 240000); }
  private void finish(Job j, String why, Throwable e) {
    if (j.over) return; j.over = true; android.util.Log.i("Madison", "painted " + j.kind + (j.pano ? " two pages" : "") + (j.fresh ? " fresh" : "") + (j.lively() ? " touched" : "") + " " + j.w + "x" + j.h + " in " + (SystemClock.elapsedRealtime() - j.from) + " ms" + (j.out != null && j.out.contains("\"say\":[") ? ", with words" : "") + (why == null ? "" : ", " + why));
    if (why != null) { Store.note(c, "painting: " + why, e); if (++fails > 2) { fails = 0; end(); it = null; Iterator<Job> i = line.iterator(); while (i.hasNext()) for (Runnable r : i.next().then) r.run(); line.clear(); } } else fails = 0;
    for (Runnable r : j.then) try { r.run(); } catch (Exception x) { /* it was only waiting */ }
    if (cur == j) cur = null; idle = SystemClock.elapsedRealtime(); if (it == this) next(); else if (!busy()) Keep.free();
  }
  @Override void lost() { MAIN.post(new Runnable() { public void run() { Job j = cur; if (it == Engine.this) it = null; if (j != null && !j.over) finish(j, "memory was needed elsewhere", null); for (Job q : line) for (Runnable r : q.then) r.run(); line.clear(); end(); } }); }

  // ---- answers from the page ----
  @JavascriptInterface public void engineUp() { MAIN.post(new Runnable() { public void run() { up = true; next(); } }); }
  @JavascriptInterface public void frame(String id, String set, int i, String b64) {
    beat = SystemClock.elapsedRealtime(); Job j = cur; if (j == null || !j.id.equals(id) || j.over) return;
    try {
      byte[] b = Base64.decode(b64, Base64.DEFAULT); Bitmap p = BitmapFactory.decodeByteArray(b, 0, b.length); if (p == null) return;
      // half the memory of a full picture, with fine grain so the night sky stays smooth
      Bitmap q = Bitmap.createBitmap(p.getWidth(), p.getHeight(), Bitmap.Config.RGB_565); new Canvas(q).drawBitmap(p, 0, 0, new Paint(Paint.DITHER_FLAG | Paint.FILTER_BITMAP_FLAG)); p.recycle();
      synchronized (j) { if ("lake".equals(set)) { j.row = i; j.lake.add(q); } else ("act".equals(set) ? j.act : j.loop).add(q); }
    } catch (Throwable e) { Store.note(c, "unpacking a picture", e); }
  }
  @JavascriptInterface public void ready(final String id, String set) { MAIN.post(new Runnable() { public void run() { Job j = cur; if (j != null && j.id.equals(id) && !j.over && !j.act.isEmpty()) { j.actAt = SystemClock.elapsedRealtime(); try { Widgets.show(c, j, true); } catch (Throwable e) { Store.note(c, "showing a touch", e); } } } }); }
  /** The first picture of a new widget goes up at once; the ones that make it move follow. */
  @JavascriptInterface public void first(final String id, final String json) { MAIN.post(new Runnable() { public void run() { Job j = cur; if (j == null || !j.id.equals(id) || j.over) return; j.out = json; boolean all = true; for (int w : j.widgets) all &= Widgets.seen.contains(w); if (!all) try { Widgets.show(c, j, false); } catch (Throwable e) { Store.note(c, "showing the first", e); } } }); }
  @JavascriptInterface public void done(final String id, final String json) {
    MAIN.post(new Runnable() { public void run() {
      final Job j = cur; if (j == null || !j.id.equals(id) || j.over) return; j.out = json;
      long wait = j.actAt == 0 ? 0 : Math.max(0, j.actAt + 12 * 68 + 60 - SystemClock.elapsedRealtime());
      MAIN.postDelayed(new Runnable() { public void run() { if (j.over) return; Throwable bad = null; try { if (!j.loop.isEmpty()) Widgets.show(c, j, false); } catch (Throwable e) { bad = e; } finish(j, bad == null ? null : "showing it", bad); } }, wait);
    } });
  }
  @JavascriptInterface public void failed(final String id, final String why) { MAIN.post(new Runnable() { public void run() { Job j = cur; if (j != null && j.id.equals(id)) finish(j, why, null); } }); }
  @JavascriptInterface public void beat() { beat = SystemClock.elapsedRealtime(); }
  @JavascriptInterface public void haptic(String k) {}
  @JavascriptInterface public void changed(String k) {}

  /** A whole picture with its four corners rounded, soft at the edge. */
  static Bitmap round(Bitmap b, float r) {
    Bitmap q = Bitmap.createBitmap(b.getWidth(), b.getHeight(), Bitmap.Config.ARGB_8888); Paint p = new Paint(Paint.ANTI_ALIAS_FLAG); p.setShader(new BitmapShader(b, Shader.TileMode.CLAMP, Shader.TileMode.CLAMP)); new Canvas(q).drawRoundRect(new RectF(0, 0, b.getWidth(), b.getHeight()), r, r, p); return q;
  }
  /** The part of a picture that belongs to one page of the two-page view: round at the outer corners, straight where the pages meet. */
  static Bitmap cut(Bitmap b, int from, int w, boolean right, float r) {
    int h = b.getHeight(); Bitmap q = Bitmap.createBitmap(w, h, Bitmap.Config.ARGB_8888); BitmapShader s = new BitmapShader(b, Shader.TileMode.CLAMP, Shader.TileMode.CLAMP); Matrix m = new Matrix(); m.setTranslate(-from, 0); s.setLocalMatrix(m);
    Paint p = new Paint(Paint.ANTI_ALIAS_FLAG); p.setShader(s); float a = right ? 0 : r, z = right ? r : 0; Path e = new Path(); e.addRoundRect(new RectF(0, 0, w, h), new float[] {a, a, z, z, z, z, a, a}, Path.Direction.CW); new Canvas(q).drawPath(e, p); return q;
  }
}
