package com.danish.madison;

import android.app.job.JobInfo;
import android.app.job.JobParameters;
import android.app.job.JobScheduler;
import android.app.job.JobService;
import android.content.ComponentName;
import android.content.Context;
import android.os.Build;

/** Keeps the app awake while a widget is being painted. Without it Android may put the painter to sleep halfway, and the old picture would stay. */
public class Keep extends JobService {
  private static Keep me; private static JobParameters now; private static boolean asked;
  /** Main thread only. */
  static void hold(Context c) {
    if (asked) return; asked = true;
    try {
      JobScheduler s = (JobScheduler) c.getSystemService(Context.JOB_SCHEDULER_SERVICE); ComponentName n = new ComponentName(c, Keep.class); int r = JobScheduler.RESULT_FAILURE;
      if (Build.VERSION.SDK_INT >= 31) try { JobInfo.Builder b = new JobInfo.Builder(51, n); JobInfo.Builder.class.getMethod("setExpedited", boolean.class).invoke(b, true); r = s.schedule(b.build()); } catch (Exception e) { /* the ordinary way, below */ }
      if (r != JobScheduler.RESULT_SUCCESS) s.schedule(new JobInfo.Builder(52, n).setOverrideDeadline(0).build());
    } catch (Exception e) { asked = false; Store.note(c, "staying awake", e); }
  }
  static void free() { asked = false; if (me != null && now != null) { JobParameters p = now; now = null; me.jobFinished(p, false); } }
  @Override public boolean onStartJob(JobParameters p) { me = this; if (!Engine.busy()) { asked = false; return false; } if (now != null) jobFinished(now, false); now = p; return true; }
  @Override public boolean onStopJob(JobParameters p) { now = null; asked = false; return false; }
}
