package com.danish.madison;

import android.content.Context;
import android.content.Intent;
import android.graphics.Paint;
import android.view.View;
import android.widget.RemoteViews;
import android.widget.RemoteViewsService;
import java.util.ArrayList;
import java.util.List;
import org.json.JSONObject;

/** The rows of the task list on the home screen. */
public class Rows extends RemoteViewsService {
  @Override public RemoteViewsFactory onGetViewFactory(Intent i) { return new Made(getApplicationContext()); }
  static final class Made implements RemoteViewsFactory {
    final Context c; List<JSONObject> l = new ArrayList<JSONObject>();
    Made(Context c) { this.c = c; }
    public void onCreate() {} public void onDestroy() {}
    public void onDataSetChanged() { l = Store.tasks(c); }
    public int getCount() { return l.size(); }
    public RemoteViews getViewAt(int n) {
      RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.row); if (n >= l.size()) return v; JSONObject t = l.get(n); boolean done = t.optLong("done", 0) != 0; String due = done ? "" : Store.due(t);
      v.setTextViewText(R.id.txt, t.optString("text")); v.setInt(R.id.txt, "setPaintFlags", Paint.ANTI_ALIAS_FLAG | (done ? Paint.STRIKE_THRU_TEXT_FLAG : 0)); v.setTextColor(R.id.txt, done ? 0xA6FFFFFF : 0xFFFFFFFF); v.setImageViewResource(R.id.ck, done ? R.drawable.box_on : R.drawable.box_off); v.setContentDescription(R.id.ck, done ? "Done" : "Not done");
      v.setTextViewText(R.id.due, due); v.setViewVisibility(R.id.due, due.isEmpty() ? View.GONE : View.VISIBLE); v.setTextColor(R.id.due, due.contains("late") || due.startsWith("Yesterday") ? 0xFFFFB38A : 0xCCFFFFFF);
      v.setOnClickFillInIntent(R.id.row, new Intent().putExtra("id", t.optString("id"))); return v;
    }
    public RemoteViews getLoadingView() { return null; }
    public int getViewTypeCount() { return 1; }
    public long getItemId(int n) { return n < l.size() ? l.get(n).optString("id").hashCode() : n; }
    public boolean hasStableIds() { return true; }
  }
}
