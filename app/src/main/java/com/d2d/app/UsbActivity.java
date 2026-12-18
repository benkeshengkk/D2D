package com.d2d.app;

import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;

import com.d2d.app.entity.AppData;
import com.d2d.app.helper.MyBroadcastReceiver;
import com.d2d.app.helper.PublicTools;

public class UsbActivity extends Activity {

  @Override
  public void onCreate(Bundle savedInstanceState) {
    super.onCreate(savedInstanceState);
    if (AppData.mainActivity == null) startActivity(new Intent(this, MainActivity.class));
    else {
      Intent intent = new Intent();
      intent.setAction(MyBroadcastReceiver.ACTION_UPDATE_USB);
      sendBroadcast(intent);
    }
    finish();
  }
}