package com.danish.madison;

import android.content.Context;
import org.json.JSONArray;
import org.json.JSONObject;

/** What the weather is about to do, as the forecast and the official warnings have it. */
final class Soon {
  static final long HOUR = 3600000L;
  String k, n, say; long at, to; boolean hard, urgent;
  /** The next to come within twelve hours, or something severe within a day; null if nothing is coming, or if the news is too old to trust. */
  static Soon next(Context c, long t) {
    try {
      JSONObject o = Store.obj(c, "soon"); if (t - o.optLong("at") > 8 * HOUR) return null; JSONArray a = o.optJSONArray("l"); Soon first = null; if (a == null) return null;
      for (int i = 0; i < a.length(); i++) {
        JSONObject q = a.getJSONObject(i); Soon s = new Soon(); s.k = q.getString("k"); s.n = q.optString("n"); s.say = q.optString("say"); s.at = q.getLong("at"); s.to = q.optLong("to"); s.hard = q.optBoolean("hard"); s.urgent = q.optBoolean("urgent");
        if (s.urgent && s.to > t) return s; if (s.urgent || s.at <= t + 30000 || s.at - t > (s.hard ? 24 : 12) * HOUR) continue; if (first == null) { first = s; if (s.hard) return s; } else if (s.hard && s.at - first.at <= 6 * HOUR) return s;
      }
      return first;
    } catch (Exception e) { Store.note(c, "what is coming", e); return null; }
  }
  String in(long t) { long m = Math.round((at - t) / 60000.0); return m <= 0 ? "now" : m < 8 ? "soon" : m < 58 ? "in " + Math.max(10, Math.round(m / 5f) * 5) + " min" : "in " + Math.max(1, Math.round(m / 60f)) + " h"; }
  String brief() { return "pour".equals(k) ? "Rain" : "storm".equals(k) ? "Storm" : "blizzard".equals(k) ? "Snowstorm" : "ice".equals(k) ? "Ice" : "wind".equals(k) ? "Wind" : "flood".equals(k) ? "Flood" : "cold".equals(k) ? "Cold" : "heat".equals(k) ? "Heat" : "fog".equals(k) ? "Fog" : n; }
  static int pic(String k, boolean d) {
    if ("rain".equals(k)) return d ? R.layout.wx_rain_d : R.layout.wx_rain_l; if ("pour".equals(k) || "flood".equals(k)) return d ? R.layout.wx_pour_d : R.layout.wx_pour_l; if ("storm".equals(k)) return d ? R.layout.wx_storm_d : R.layout.wx_storm_l; if ("hail".equals(k)) return d ? R.layout.wx_hail_d : R.layout.wx_hail_l;
    if ("snow".equals(k)) return d ? R.layout.wx_snow_d : R.layout.wx_snow_l; if ("blizzard".equals(k)) return d ? R.layout.wx_blizzard_d : R.layout.wx_blizzard_l; if ("ice".equals(k)) return d ? R.layout.wx_ice_d : R.layout.wx_ice_l; if ("wind".equals(k)) return d ? R.layout.wx_wind_d : R.layout.wx_wind_l;
    if ("twister".equals(k)) return d ? R.layout.wx_twister_d : R.layout.wx_twister_l; if ("cold".equals(k)) return d ? R.layout.wx_cold_d : R.layout.wx_cold_l; if ("heat".equals(k)) return d ? R.layout.wx_heat_d : R.layout.wx_heat_l; return d ? R.layout.wx_fog_d : R.layout.wx_fog_l;
  }
}
