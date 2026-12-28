package com.danish.madison;

import android.content.Context;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.BitmapShader;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.ComposeShader;
import android.graphics.LinearGradient;
import android.graphics.Matrix;
import android.graphics.Paint;
import android.graphics.Path;
import android.graphics.PorterDuff;
import android.graphics.RadialGradient;
import android.graphics.RectF;
import android.graphics.Shader;
import android.graphics.Typeface;
import android.text.TextPaint;
import android.text.TextUtils;
import java.io.InputStream;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.Random;
import org.json.JSONArray;
import org.json.JSONObject;

/** Draws the day, in two sheets: the sky behind, and the city with everything written on it in front. Between them the home screen itself moves the clouds, the rain, the snow, the birds and the stars. From left to right the hours go by, and the light over Madison goes by with them: the same 3D city, lit for the morning on the left and for the night on the right. The sun and the
 *  moon follow the paths they really take today, and the white line is now. */
final class DayPic {
  private static final Typeface MED = Typeface.create("sans-serif-medium", Typeface.NORMAL), REG = Typeface.create("sans-serif", Typeface.NORMAL);
  private static final String[] LOOK = {"late", "sunrise", "day", "afternoon", "sunset", "dusk", "night"};
  private static final int[][] SKY = {{0xFF0A1330, 0xFF14264C, 0xFF2B4468}, {0xFF4F80C2, 0xFF8FA9D2, 0xFFFFD2A8}, {0xFF3D93DB, 0xFF82C6EE, 0xFFDAF1F6}, {0xFF4790D4, 0xFF93C8EA, 0xFFF6E7C2}, {0xFF3B589E, 0xFF7C80B4, 0xFFFFB67C}, {0xFF1B2459, 0xFF3A4180, 0xFF956A8C}, {0xFF0D1330, 0xFF1D2755, 0xFF3F4379}};
  private Canvas g; private final Context c; private final Day d; private final int W, H; private final float h0, h1, up, down, yb, yt; private final float[] knot; private double[] sun, moon; private double lit; private boolean wax; private RectF orb;

  /** Something that moves: which drawing, and where it goes, in dp. */
  static final class Move { final String what; final float x, y, w, h; Move(String what, float x, float y, float w, float h) { this.what = what; this.x = x; this.y = y; this.w = w; this.h = h; } @Override public String toString() { return what + Math.round(x) + "," + Math.round(y) + "," + Math.round(w) + "," + Math.round(h); } }
  final List<Move> moves = new ArrayList<Move>(); Bitmap back, front; float nx, ny; private double[] cover; private String[] falls;
  static DayPic paint(Context c, Day d, int w, int h, float k, float round) {
    int pw = Math.round(w * k), ph = Math.round(h * k); DayPic p = new DayPic(c, d, null, w, h); Bitmap a = Bitmap.createBitmap(pw, ph, Bitmap.Config.ARGB_8888), b = Bitmap.createBitmap(pw, ph, Bitmap.Config.ARGB_8888);
    p.g = new Canvas(a); p.g.scale(k, k); p.heaven(); p.g = new Canvas(b); p.g.scale(k, k); p.paths(); p.city(); p.now(); p.events(); p.words(); p.alive(); p.back = soft(a, round * k); p.front = soft(b, round * k); return p;
  }
  /** Round corners, soft at the edge. */
  private static Bitmap soft(Bitmap b, float r) { Bitmap o = Bitmap.createBitmap(b.getWidth(), b.getHeight(), Bitmap.Config.ARGB_8888); Paint p = new Paint(Paint.ANTI_ALIAS_FLAG); p.setShader(new BitmapShader(b, Shader.TileMode.CLAMP, Shader.TileMode.CLAMP)); new Canvas(o).drawRoundRect(new RectF(0, 0, b.getWidth(), b.getHeight()), r, r, p); b.recycle(); return o; }
  private DayPic(Context c, Day d, Canvas g, int w, int h) {
    this.c = c; this.d = d; this.g = g; W = w; H = h; JSONObject wx = Store.obj(c, "madisonWx"); double[] s = suns(d.now); up = (float) wx.optDouble("rise", s[0]) / 60; down = (float) wx.optDouble("set", s[1]) / 60;
    float a = 6, b = 24; for (Day.Ev e : d.timed) a = Math.min(a, (float) Math.floor(hour(e.from))); h0 = Math.max(0, Math.min(a, (float) Math.floor(up))); h1 = b; float low = Math.min(W * .2307f, H * .52f); yb = H - low * .42f; yt = Math.min(62, H * .33f);
    try { JSONObject o = Store.obj(c, "dayWx"); if (Store.day(d.now).equals(o.optString("day"))) { cover = list(o.getJSONArray("c")); JSONArray q = o.getJSONArray("k"); falls = new String[24]; for (int i = 0; i < 24; i++) falls[i] = q.optString(i, ""); } } catch (Exception e) { cover = null; falls = null; }
    knot = new float[] {up - 1.5f, up, up + 1.7f, down - 1.9f, down - .05f, down + .7f, down + 2}; for (int i = 1; i < 7; i++) knot[i] = Math.max(knot[i], knot[i - 1] + .05f);
    try { JSONObject o = Store.obj(c, "sky24"); if (Store.day(d.now).equals(o.optString("day"))) { sun = list(o.getJSONArray("sun")); moon = list(o.getJSONArray("moon")); lit = o.optDouble("lit", .5); wax = o.optBoolean("wax"); } } catch (Exception e) { sun = moon = null; }
    if (sun == null) { sun = new double[49]; for (int i = 0; i < 49; i++) { double f = (i / 2.0 - up) / Math.max(1, down - up); sun[i] = f <= 0 || f >= 1 ? -5 : Math.sin(Math.PI * f) * 30; } } if (moon == null) { double age = ((d.now / 86400000.0 + 2440587.5 - 2451550.1) / 29.530588853) % 1; lit = (1 - Math.cos(2 * Math.PI * age)) / 2; wax = age < .5; }
  }
  private static double[] list(JSONArray a) throws Exception { double[] r = new double[a.length()]; for (int i = 0; i < r.length; i++) r[i] = a.getDouble(i); return r; }
  private float hour(long t) { return (t - d.t0) / 3600000f; }
  private float x(float h) { return (h - h0) / (h1 - h0) * W; }
  private static double at(double[] a, float h) { float i = Math.max(0, Math.min(a.length - 1.001f, h * 2)); int k = (int) i; return a[k] + (a[k + 1] - a[k]) * (i - k); }
  /** Sunrise and sunset by the usual formula, in minutes, for when nothing has been fetched yet. */
  private static double[] suns(long t) { java.util.Calendar k = java.util.Calendar.getInstance(Store.MADISON); k.setTimeInMillis(t); double n = k.get(java.util.Calendar.DAY_OF_YEAR), b = 2 * Math.PI * (n - 81) / 364, eq = 9.87 * Math.sin(2 * b) - 7.53 * Math.cos(b) - 1.5 * Math.sin(b), dec = Math.toRadians(23.45) * Math.sin(2 * Math.PI * (284 + n) / 365), lat = Math.toRadians(43.073), ha = Math.toDegrees(Math.acos((Math.sin(Math.toRadians(-.833)) - Math.sin(lat) * Math.sin(dec)) / (Math.cos(lat) * Math.cos(dec)))), off = Store.MADISON.getOffset(t) / 60000.0, noon = 720 + 4 * 89.401 - eq + off; return new double[] {noon - 4 * ha, noon + 4 * ha}; }
  /** Which of the five sets of pictures the city wears now, by the same rules as the live view. */
  static String season(Context c) { JSONObject w = Store.obj(c, "madisonWx"); double sd = w.optDouble("sd", 0); if (sd >= .8) return "snow"; int k = Integer.parseInt(Store.fmt("Mdd", System.currentTimeMillis())); return k >= 405 && k < 601 ? "spring" : k >= 601 && k < 922 ? "summer" : k >= 922 && k < 1118 ? "fall" : "winter"; }

  private static int mix(int a, int b, float f) { return Color.argb(255, Math.round(Color.red(a) + (Color.red(b) - Color.red(a)) * f), Math.round(Color.green(a) + (Color.green(b) - Color.green(a)) * f), Math.round(Color.blue(a) + (Color.blue(b) - Color.blue(a)) * f)); }
  private int[] sky(float h) { int i = 0; while (i < 6 && h > knot[i + 1]) i++; if (h <= knot[0]) return SKY[0]; if (i >= 6) return SKY[6]; float f = Math.max(0, Math.min(1, (h - knot[i]) / (knot[i + 1] - knot[i]))); f = f * f * (3 - 2 * f); return new int[] {mix(SKY[i][0], SKY[i + 1][0], f), mix(SKY[i][1], SKY[i + 1][1], f), mix(SKY[i][2], SKY[i + 1][2], f)}; }
  /** 0 by day, 1 in full night. */
  private float dark(float h) { float a = (h - down - .3f) / 1.1f, b = (up - .3f - h) / 1.0f; return Math.max(0, Math.min(1, Math.max(a, b))); }

  /** How much of the sky is covered at that hour, 0 to 1. */
  private float grey(float h) { if (cover == null || cover.length < 24) return 0; float i = Math.max(0, Math.min(22.99f, h - .5f)); int k = (int) i; return (float) (cover[k] + (cover[k + 1] - cover[k]) * (i - k)) / 100; }
  private String fall(float h) { return falls == null ? "" : falls[Math.max(0, Math.min(23, (int) h))]; }
  /** The clouds stand where the forecast has them, with the rain or the snow under them; birds cross the light hours and the stars twinkle in the dark ones. */
  private void alive() {
    float top = yt - 12, step = 44; int n = 0; float n0 = hour(d.now);
    // what falls, in strips side by side, as wide as the hours it lasts
    for (int h = (int) h0; h < 24; h++) { String f = fall(h); if (f.isEmpty()) continue; int e = h; while (e + 1 < 24 && !fall(e + 1).isEmpty() && white(fall(e + 1)) == white(f)) e++; float a = Math.max(0, x(h)), b = Math.min(W, x(e + 1)), w = Math.max(20, b - a), t = 38; int k = Math.max(1, Math.round(w / t)); float y0 = top + 20, hh = H - 26 - y0; for (int i = 0; i < k && moves.size() < 9; i++) moves.add(new Move((white(f) ? "dy_snow" : "dy_rain") + (i % 2), a + w * i / k, y0, w / k, hh)); h = e; }
    for (float u = step * .3f; u < W && n < 9; u += step) { float h = h0 + (h1 - h0) * u / W, q = grey(h); boolean wet = !fall(h).isEmpty(); int i = Math.round(u / step); if (!wet && (q < .28f || q < .6f && i % 2 == 0)) continue; float z = wet ? 1.12f : .72f + .4f * q, w = 62 * z, v = top + new float[] {3, 15, 7, 19}[i % 4] - (wet ? 6 : 0); boolean low = Math.abs(h - up) < .9f || Math.abs(h - down) < .9f; moves.add(new Move("dy_cloud" + i % 3 + (dark(h) > .5f ? wet ? "x" : "n" : low ? "s" : wet ? "g" : "d"), u - w / 2, v, w, w * .45f)); n++; }
    if (n0 > up && n0 < down && fall(n0).isEmpty()) { float a = Math.max(0, x(up)), b = Math.min(W, x(down)), w = b - a; if (w > 70) moves.add(new Move("dy_birds", a, yt + 4, w, w * .36f)); }
    float[][] night = {{Math.max(h0, 0), up - .6f}, {down + .9f, h1}}; for (float[] q : night) { float a = Math.max(0, x(q[0])), b = Math.min(W, x(q[1])); for (float u = a; u + 34 < b; u += 74) { float h = h0 + (h1 - h0) * (u + 30) / W; if (grey(h) < .7f && fall(h).isEmpty() && moves.size() < 20) moves.add(new Move("dy_stars", u, 4, Math.min(70, b - u), Math.min(70, b - u) * .8f)); } }
  }
  private static boolean white(String f) { return "snow".equals(f) || "blizzard".equals(f); }

  private void heaven() {
    int n = 220, m = 40; int[] px = new int[n * m]; for (int i = 0; i < n; i++) { float hr = h0 + (h1 - h0) * i / (n - 1f), q = Math.max(0, Math.min(1, (grey(hr) - .45f) / .5f)); q = q * q * (3 - 2 * q); int[] s = sky(hr).clone(); if (q > 0) { float dk = dark(hr); int[] e = {mix(0xFF7F95B4, 0xFF141B38, dk), mix(0xFFA6B8CC, 0xFF202A4E, dk), mix(0xFFD3DBE4, 0xFF38426A, dk)}; for (int j = 0; j < 3; j++) s[j] = mix(s[j], e[j], q * (dk > .5f ? .55f : .62f)); } for (int j = 0; j < m; j++) { float f = Math.min(1, j / (m * .86f)); px[j * n + i] = f < .6f ? mix(s[0], s[1], f / .6f) : mix(s[1], s[2], (f - .6f) / .4f); } }
    Bitmap b = Bitmap.createBitmap(px, n, m, Bitmap.Config.ARGB_8888); g.drawBitmap(b, null, new RectF(0, 0, W, H), new Paint(Paint.FILTER_BITMAP_FLAG | Paint.DITHER_FLAG)); b.recycle();
    Random r = new Random(4217); Paint p = new Paint(Paint.ANTI_ALIAS_FLAG); for (int i = 0; i < W * .55; i++) { float u = r.nextFloat() * W, v = r.nextFloat() * r.nextFloat() * yb, k = dark(h0 + (h1 - h0) * u / W) * (1 - .85f * grey(h0 + (h1 - h0) * u / W)); float q = r.nextFloat(), z = .35f + r.nextFloat() * r.nextFloat() * .9f; if (k < .05f) continue; p.setColor(Color.argb((int) (255 * k * (.35f + .6f * q)), 255, 250 - (i % 3) * 8, 236 + (i % 3) * 9)); g.drawCircle(u, v, z, p); }
    // the glow where the sun comes up and goes down
    for (float h : new float[] {up, down}) if (h > h0) { float u = x(h), q = W * .2f; Paint o = new Paint(); o.setShader(new RadialGradient(u, yb + 6, q, new int[] {0xB3FFE6B0, 0x4DFFBE84, 0x00FFA878}, new float[] {0, .4f, 1}, Shader.TileMode.CLAMP)); g.save(); g.scale(1, .72f, u, yb + 6); g.drawCircle(u, yb + 6, q, o); g.restore(); }
  }
  private float top(double[] a, float lo, float hi) { double m = 1; for (float h = lo; h <= hi; h += .5f) m = Math.max(m, at(a, h)); return (float) m; }
  private void paths() {
    Paint p = new Paint(Paint.ANTI_ALIAS_FLAG); float sm = top(sun, up, down), n = hour(d.now); int k = Math.max(26, W / 11);
    for (int i = 0; i <= k; i++) { float h = up + (down - up) * i / k; p.setColor(Color.argb(h < n ? 105 : 190, 255, 255, 255)); g.drawCircle(x(h), ySun(h, sm), 1.05f, p); }
    float mm = 1; if (moon != null) { mm = Math.max(34, top(moon, 0, 23.9f)); for (float h = Math.max(h0, 0); h < 23.95f; h += (h1 - h0) / W * 10) { double a = at(moon, h); float q = dark(h); if (a < 0 || q < .1f) continue; p.setColor(Color.argb((int) (120 * q), 214, 224, 255)); g.drawCircle(x(h), yMoon(a, mm), .95f, p); } }
    boolean day = n > up - .2f && n < down + .2f;
    // the moon: where it is now by night; by day, waiting where it will stand high this evening
    if (moon != null) { float h = n; if (day || at(moon, h) < 1) { h = -1; for (float q = Math.max(down + 1, n); q < 23.6f; q += .25f) if (at(moon, q) > 4) { h = q; if (at(moon, q) > 16 || q > 22) break; } } if (h >= 0) moon(x(h), yMoon(at(moon, h), mm), 9.5f, day ? .82f : 1); }
    if (day) { float u = x(Math.max(up, Math.min(down, n))), v = ySun(Math.max(up, Math.min(down, n)), sm), r = 12.5f; orb = new RectF(u - r - 1, v - r - 1, u + r + 1, v + r + 1); boolean low = n < up + 1 || n > down - 1; Paint o = new Paint(Paint.ANTI_ALIAS_FLAG); o.setShader(new RadialGradient(u, v, r * 4.2f, new int[] {0xCCFFF6D6, 0x59FFEDB8, 0x1FFFEDB8, 0x00FFEDB8}, new float[] {.2f, .4f, .66f, 1}, Shader.TileMode.CLAMP)); g.drawCircle(u, v, r * 4.2f, o);
      o.setShader(new RadialGradient(u - r * .3f, v - r * .34f, r * 1.5f, low ? new int[] {0xFFFFF0C0, 0xFFFFC064, 0xFFFF9248} : new int[] {0xFFFFFBE6, 0xFFFFE07A, 0xFFFFC046}, new float[] {0, .55f, 1}, Shader.TileMode.CLAMP)); g.drawCircle(u, v, r, o); }
  }
  private float ySun(float h, float m) { return yb + 3 - (yb + 3 - yt) * (float) Math.pow(Math.max(0, Math.min(1, at(sun, h) / m)), .8); }
  private float yMoon(double a, float m) { return yb + 3 - (yb + 3 - yt - 4) * (float) Math.pow(Math.max(0, Math.min(1, a / m)), .8); }
  private void moon(float u, float v, float r, float al) {
    Paint p = new Paint(Paint.ANTI_ALIAS_FLAG); p.setShader(new RadialGradient(u, v, r * 3.2f, new int[] {Color.argb((int) (110 * al), 214, 226, 255), 0x00D6E2FF}, null, Shader.TileMode.CLAMP)); g.drawCircle(u, v, r * 3.2f, p); g.save(); g.rotate(wax ? -24 : 24, u, v); p.setShader(null); p.setColor(Color.argb((int) (150 * al), 48, 58, 104)); g.drawCircle(u, v, r, p);
    Path q = new Path(); int n = 40; for (int i = 0; i <= n; i++) { double t = -Math.PI / 2 + Math.PI * i / n; float px = (float) Math.cos(t) * r * (wax ? 1 : -1), py = (float) Math.sin(t) * r; if (i == 0) q.moveTo(u + px, v + py); else q.lineTo(u + px, v + py); } double w = 1 - 2 * lit; for (int i = n; i >= 0; i--) { double t = -Math.PI / 2 + Math.PI * i / n; q.lineTo(u + (float) (Math.cos(t) * r * w) * (wax ? 1 : -1), v + (float) Math.sin(t) * r); } q.close();
    p.setColor(Color.argb((int) (255 * al), 246, 247, 252)); g.drawPath(q, p); g.save(); g.clipPath(q); p.setColor(Color.argb((int) (52 * al), 110, 124, 176)); float[][] sp = {{-.34f, -.28f, .27f}, {-.02f, -.42f, .19f}, {.28f, -.2f, .2f}, {-.44f, .1f, .22f}, {.3f, .14f, .15f}, {-.16f, .36f, .15f}}; for (float[] s : sp) g.drawCircle(u + s[0] * r, v + s[1] * r, s[2] * r, p); g.restore(); g.restore();
  }
  /** The city, seven times over in the light of seven hours, each fading into the next where its hour comes. */
  private void city() {
    float sh = W * .2307f, y = H - Math.min(sh, H * .52f); String s = season(c), key = s + W + "x" + H + java.util.Arrays.toString(knot) + h0; if (key.equals(keptKey) && kept != null) { g.drawBitmap(kept, null, new RectF(0, y, W, y + sh), new Paint(Paint.FILTER_BITMAP_FLAG)); hours(); return; } BitmapFactory.Options o = new BitmapFactory.Options(); Bitmap sheet = null; Canvas q = null; float z = 1;
    for (int i = 0; i < 7; i++) {
      Bitmap b = null; try { InputStream in = c.getAssets().open("www/img/day/" + s + "_" + LOOK[i] + ".webp"); b = BitmapFactory.decodeStream(in, null, o); in.close(); } catch (Exception e) { Store.note(c, "the city of the schedule", e); } if (b == null) continue;
      if (sheet == null) { sheet = Bitmap.createBitmap(b.getWidth(), b.getHeight(), Bitmap.Config.ARGB_8888); q = new Canvas(sheet); q.drawBitmap(b, 0, 0, null); z = b.getWidth() / (float) W; }
      else { float a = x(knot[i - 1]) * z, e = x(knot[i]) * z; if (e <= 0) { q.drawColor(0, PorterDuff.Mode.CLEAR); q.drawBitmap(b, 0, 0, null); } else if (a < b.getWidth()) { Paint p = new Paint(Paint.FILTER_BITMAP_FLAG | Paint.DITHER_FLAG); Shader m = new LinearGradient(a, 0, Math.max(e, a + 1), 0, 0x00FFFFFF, 0xFFFFFFFF, Shader.TileMode.CLAMP), t = new BitmapShader(b, Shader.TileMode.CLAMP, Shader.TileMode.CLAMP); p.setShader(new ComposeShader(t, m, PorterDuff.Mode.DST_IN)); p.setXfermode(new android.graphics.PorterDuffXfermode(PorterDuff.Mode.SRC_ATOP)); q.drawRect(0, 0, b.getWidth(), b.getHeight(), p); } }
      b.recycle();
    }
    if (sheet != null) { g.drawBitmap(sheet, null, new RectF(0, y, W, y + sh), new Paint(Paint.FILTER_BITMAP_FLAG)); kept = sheet; keptKey = key; } hours();
  }
  private static Bitmap kept; private static String keptKey;
  private void hours() {
    // the hours stand on a soft shade along the bottom edge
    Paint p = new Paint(); p.setShader(new LinearGradient(0, H - 34, 0, H, 0x00081230, 0x8C081230, Shader.TileMode.CLAMP)); g.drawRect(0, H - 34, W, H, p); TextPaint t = text(10.5f, MED, 0xE6FFFFFF); int step = W < 250 ? 6 : 3; for (int h = 0; h < 24; h++) if (h > h0 + .4f && h % step == 0 && h < h1) { String w = h == 12 ? "Noon" : (h % 12 == 0 ? 12 : h % 12) + (h < 12 ? " am" : " pm"); float u = x(h), l = t.measureText(w); if (u - l / 2 < 6 || u + l / 2 > W - 6) continue; g.drawText(w, u - l / 2, H - 7.5f, t); Paint k = new Paint(); k.setColor(0x73FFFFFF); g.drawRect(u - .4f, H - 21.5f, u + .4f, H - 18.5f, k); }
  }
  private void now() { float n = hour(d.now); if (n < h0 || n > h1) return; float u = x(n), a = yt - 14; if (n > up - .2f && n < down + .2f) a = Math.min(H - 60, ySun(Math.max(up, Math.min(down, n)), top(sun, up, down)) + 16); Paint p = new Paint(Paint.ANTI_ALIAS_FLAG); p.setShader(new LinearGradient(0, a, 0, H, new int[] {0x00FFFFFF, 0xF2FFFFFF, 0xF2FFFFFF}, new float[] {0, .22f, 1}, Shader.TileMode.CLAMP)); p.setShadowLayer(3, 0, 0, 0x66081230); g.drawRoundRect(new RectF(u - .9f, a, u + .9f, H - 19), .9f, .9f, p); p.setShader(null); p.setColor(0xFFFFFFFF); g.drawCircle(u, H - 19, 2.6f, p); nx = u; ny = H - 19; }
  private TextPaint text(float size, Typeface f, int col) { TextPaint t = new TextPaint(Paint.ANTI_ALIAS_FLAG | Paint.SUBPIXEL_TEXT_FLAG); t.setTextSize(size); t.setTypeface(f); t.setColor(col); t.setShadowLayer(3.2f, 0, .6f, 0x99081230); return t; }
  private static String shortClock(long t) { return Store.fmt("h:mm", t).replace(":00", "") + (Store.fmt("a", t).toLowerCase(Locale.US).startsWith("a") ? " am" : " pm"); }

  /** Each event has its bar on the ground, as long as it lasts, and a label above it, held by a thin stem. */
  private void events() {
    if (d.timed.isEmpty()) return; float ch = 20, y1 = H - 27, y0 = Math.max(48, yt - 16); int lanes = Math.max(1, (int) ((y1 - 6 - y0) / (ch + 3))); Day.Ev next = d.next(); List<Object[]> l = null; int over = 0;
    for (Day.Ev e : d.timed) { float a = Math.max(0, x(hour(e.from))), b = Math.min(W, x(Math.min(h1, hour(e.to)))); boolean past = e.to <= d.now; int col = tone(e.color); Paint p = new Paint(Paint.ANTI_ALIAS_FLAG); p.setColor(Color.argb(past ? 130 : 255, 255, 255, 255)); g.drawRoundRect(new RectF(a, y1 - 1, Math.max(a + 5, b), y1 + 5), 3, 3, p); p.setColor(past ? (col & 0xFFFFFF) | 0x99000000 : col); boolean on = e.from <= d.now && !past; if (on) { p.setColor((col & 0xFFFFFF) | 0x66000000); g.drawRoundRect(new RectF(a + .9f, y1 - .1f, Math.max(a + 4.1f, b - .9f), y1 + 4.1f), 2.1f, 2.1f, p); p.setColor(col); b = Math.max(a + 5, Math.min(b, x(hour(d.now)))); } g.drawRoundRect(new RectF(a + .9f, y1 - .1f, Math.max(a + 4.1f, b - .9f), y1 + 4.1f), 2.1f, 2.1f, p); }
    // the names: whole ones clear of the sun if that works for all of them, shorter ones if not
    float m = Math.min(W * .66f, 250); float[][] wide = {{m, m}, {m, W * .36f}, {W * .46f, W * .36f}, {W * .36f, W * .3f}}; int best = 999;
    for (int go = 0; go < 8 && best > 0; go++) { List<Object[]> t = new ArrayList<Object[]>(); int[] miss = place(t, next, lanes, ch, y1, wide[go / 2], m, go % 2 == 0); int bad = miss[0] * 10 + miss[1]; if (bad < best) { best = bad; l = t; over = miss[0]; } }
    for (Object[] o : l) { float a = (Float) o[7], y = (Float) o[2]; Paint p = new Paint(Paint.ANTI_ALIAS_FLAG); p.setColor((Boolean) o[8] ? 0x66FFFFFF : 0xD9FFFFFF); float u = Math.max((Float) o[1] + 6, Math.min((Float) o[1] + (Float) o[3] - 6, a + 1.6f)); g.drawRect(u - .5f, y + ch, u + .5f, y1, p); }
    for (Object[] o : l) {
      float u = (Float) o[1], y = (Float) o[2], w = (Float) o[3]; boolean past = (Boolean) o[8], nx = (Boolean) o[9]; RectF r = new RectF(u, y, u + w, y + ch); Paint p = new Paint(Paint.ANTI_ALIAS_FLAG); p.setShadowLayer(4, 0, 1, 0x40081230); p.setColor(past ? 0x8CF4F6FB : nx ? 0xFFFFFFFF : 0xE0FFFFFF); g.drawRoundRect(r, 8, 8, p); if (nx) { Paint q = new Paint(Paint.ANTI_ALIAS_FLAG); q.setStyle(Paint.Style.STROKE); q.setStrokeWidth(1.4f); q.setColor((Integer) o[10]); g.drawRoundRect(new RectF(u + .7f, y + .7f, u + w - .7f, y + ch - .7f), 7.4f, 7.4f, q); }
      p = new Paint(Paint.ANTI_ALIAS_FLAG); p.setColor(past ? ((Integer) o[10] & 0xFFFFFF) | 0x99000000 : (Integer) o[10]); g.drawRoundRect(new RectF(u + 4, y + 4.5f, u + 7, y + ch - 4.5f), 1.5f, 1.5f, p); TextPaint t = text(11, MED, past ? 0xA61B2440 : 0xB31B2440); t.clearShadowLayer(); g.drawText((String) o[4], u + 11, y + 14, t); t.setColor(past ? 0xB31B2440 : 0xFF141C38); g.drawText((String) o[5], u + 11 + (Float) o[6] + 5, y + 14, t);
    }
    if (over > 0 && d.whole.isEmpty()) { TextPaint t = text(12, MED, 0xEBFFFFFF); String w = "+" + over + " more"; g.drawText(w, W - 14 - t.measureText(w), 25, t); }
  }
  /** A place for every name. What is still to come chooses first, the next one always with its whole name. Gives back how many found none: of those to come, and of those already over. */
  private int[] place(List<Object[]> l, Day.Ev next, int lanes, float ch, float y1, float[] wide, float most, boolean clear) {
    List<float[]> taken = new ArrayList<float[]>(); int[] miss = {0, 0}; TextPaint t = text(11, MED, 0);
    for (int turn = 0; turn < 3; turn++) for (Day.Ev e : d.timed) {
      boolean past = e.to <= d.now; if ((e == next ? 0 : past ? 2 : 1) != turn) continue; float a = Math.max(0, x(hour(e.from))); String w = shortClock(e.from); float wt = t.measureText(w); String nm = TextUtils.ellipsize(e.title, t, Math.max(34, (e == next ? most : wide[past ? 1 : 0]) - wt - 25), TextUtils.TruncateAt.END).toString();
      float wd = 11 + wt + 5 + t.measureText(nm) + 9, u = Math.max(6, Math.min(W - 6 - wd, a - 4)); boolean set = false;
      for (int k = 0; k < lanes && !set; k++) { float y = y1 - 8 - (k + 1) * (ch + 3) + 3; boolean free = !(clear && orb != null && u < orb.right && u + wd > orb.left && y < orb.bottom && y + ch > orb.top); for (float[] q : taken) if (q[0] == k && u < q[2] + 4 && u + wd > q[1] - 4) free = false; if (!free) continue; set = true; taken.add(new float[] {k, u, u + wd}); l.add(new Object[] {e, u, y, wd, w, nm, wt, a, past, e == next, tone(e.color)}); }
      if (!set) miss[past ? 1 : 0]++;
    }
    return miss;
  }
  /** A calendar's colour, deep enough to be seen on white. */
  private static int tone(int k) { if ((k & 0xFFFFFF) == 0) return 0xFF2F6FD0; float[] v = new float[3]; Color.colorToHSV(k | 0xFF000000, v); v[1] = Math.max(v[1], v[1] < .08f ? v[1] : .5f); v[2] = Math.min(v[2], .82f); return Color.HSVToColor(v); }

  private void words() {
    float r = W - 12, wmax = W * .46f; int shown = 0;
    // what lasts all day sits in the corner
    for (Day.Ev e : d.whole) { if (shown == 2) break; int rest = d.whole.size() - 2; TextPaint t = text(11, MED, 0xF5FFFFFF); String w = TextUtils.ellipsize(e.title + (shown == 1 && rest > 0 ? "  +" + rest : ""), t, wmax - 20, TextUtils.TruncateAt.END).toString(); float l = t.measureText(w) + 19, y = 10 + shown * 23; Paint p = new Paint(Paint.ANTI_ALIAS_FLAG); p.setColor(0x38081230); g.drawRoundRect(new RectF(r - l, y, r, y + 20), 10, 10, p); p.setColor(tone(e.color)); g.drawCircle(r - l + 9, y + 10, 3, p); p.setColor(0xD9FFFFFF); p.setStyle(Paint.Style.STROKE); p.setStrokeWidth(.8f); g.drawCircle(r - l + 9, y + 10, 3.2f, p); g.drawText(w, r - l + 15, y + 14, t); shown++; }
    float room = W - 28 - (shown > 0 ? wmax * .98f : 0); TextPaint t = text(16, Typeface.create("sans-serif-medium", Typeface.BOLD), 0xFFFFFFFF); g.drawText("Today's schedule", 14, 25, t); if (java.util.TimeZone.getDefault().getOffset(d.now) != Store.MADISON.getOffset(d.now)) { float x0 = 14 + t.measureText("Today's schedule") + 7; TextPaint z = text(11, MED, 0xC8FFFFFF); if (x0 + z.measureText("Madison time") < 14 + room) g.drawText("Madison time", x0, 24.5f, z); } TextPaint q = text(12, MED, 0xEBFFFFFF); String w = d.line(); if (q.measureText(w) > Math.max(120, room) && w.indexOf(", then ") > 0) w = w.substring(0, w.indexOf(", then ")); g.drawText(TextUtils.ellipsize(w, q, Math.max(120, room), TextUtils.TruncateAt.END).toString(), 14, 41, q);
  }
}
