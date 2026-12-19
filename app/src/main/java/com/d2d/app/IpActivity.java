package com.d2d.app;

import android.app.Activity;
import android.content.ClipData;
import android.content.ClipDescription;
import android.os.Bundle;
import android.util.Pair;
import android.widget.Toast;

import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.regex.Pattern;

import com.d2d.app.databinding.ActivityIpBinding;
import com.d2d.app.databinding.ItemTextBinding;
import com.d2d.app.entity.AppData;
import com.d2d.app.helper.PublicTools;
import com.d2d.app.helper.ViewTools;

public class IpActivity extends Activity {
  private ActivityIpBinding activityIpBinding;
  private ItemTextBinding publicIpv6Card;
  private boolean detectingIpv6 = false;
  private static final Pattern TAILSCALE_IPV4 = Pattern.compile("^100\\.(6[4-9]|[7-9]\\d|1[01]\\d|12[0-7])\\.\\d+\\.\\d+$");

  @Override
  public void onCreate(Bundle savedInstanceState) {
    super.onCreate(savedInstanceState);
    ViewTools.setStatusAndNavBar(this);
    ViewTools.setLocale(this);
    activityIpBinding = ActivityIpBinding.inflate(this.getLayoutInflater());
    setContentView(activityIpBinding.getRoot());
    setButtonListener();
    // 绘制UI
    drawUi();
  }

  private void drawUi() {
    // 添加IP
    Pair<ArrayList<String>, ArrayList<String>> listPair = PublicTools.getLocalIp();
    ArrayList<String> tailscaleIps = new ArrayList<>();
    for (String i : listPair.first) {
      if (TAILSCALE_IPV4.matcher(i).matches()) tailscaleIps.add(i);
      ItemTextBinding text = ViewTools.createTextCard(this, i, () -> copyText(i));
      activityIpBinding.ipv4.addView(text.getRoot());
    }
    for (String i : listPair.second) {
      ItemTextBinding text = ViewTools.createTextCard(this, i, () -> copyText(i));
      activityIpBinding.ipv6.addView(text.getRoot());
    }
    // Tailscale / ZeroTier 地址识别（100.64.0.0/10）
    if (tailscaleIps.isEmpty()) {
      activityIpBinding.tailscaleInfo.setText(R.string.ip_tailscale_none);
    } else {
      StringBuilder builder = new StringBuilder();
      for (String ip : tailscaleIps) {
        if (builder.length() > 0) builder.append(" / ");
        builder.append(ip);
      }
      activityIpBinding.tailscaleInfo.setText(getString(R.string.ip_tailscale_found, builder.toString()));
    }
    // 公网 IPv6 检测
    ItemTextBinding detectCard = ViewTools.createTextCard(this, getString(R.string.ip_detect_public_ipv6), this::detectPublicIpv6);
    activityIpBinding.publicIpv6.addView(detectCard.getRoot());
    publicIpv6Card = ViewTools.createTextCard(this, getString(R.string.ip_public_ipv6_not_detected), null);
    activityIpBinding.publicIpv6.addView(publicIpv6Card.getRoot());
  }

  private void copyText(String text) {
    AppData.clipBoard.setPrimaryClip(ClipData.newPlainText(ClipDescription.MIMETYPE_TEXT_PLAIN, text));
    Toast.makeText(this, getString(R.string.toast_copy), Toast.LENGTH_SHORT).show();
  }

  // 检测本机公网 IPv6：只访问查询公网 IP 的公共服务，不上传其他数据
  private void detectPublicIpv6() {
    if (detectingIpv6) return;
    detectingIpv6 = true;
    publicIpv6Card.text.setText(R.string.ip_detecting);
    publicIpv6Card.getRoot().setOnClickListener(null);
    new Thread(() -> {
      String result = null;
      String[] urlList = new String[]{"https://api6.ipify.org", "https://v6.ident.me"};
      for (String url : urlList) {
        String ip = httpGetText(url);
        if (ip != null && ip.contains(":") && ip.length() <= 45 && !ip.contains(" ")) {
          result = ip;
          break;
        }
      }
      final String publicIp = result;
      AppData.uiHandler.post(() -> {
        detectingIpv6 = false;
        if (publicIp != null) {
          final String address = "[" + publicIp + "]";
          publicIpv6Card.text.setText(getString(R.string.ip_public_ipv6_result, address));
          publicIpv6Card.getRoot().setOnClickListener(v -> copyText(address));
        } else {
          publicIpv6Card.text.setText(R.string.ip_public_ipv6_fail);
        }
      });
    }).start();
  }

  private String httpGetText(String url) {
    HttpURLConnection connection = null;
    try {
      connection = (HttpURLConnection) new URL(url).openConnection();
      connection.setConnectTimeout(6000);
      connection.setReadTimeout(6000);
      connection.setUseCaches(false);
      connection.setRequestProperty("Accept", "text/plain");
      if (connection.getResponseCode() != 200) return null;
      try (BufferedReader reader = new BufferedReader(new InputStreamReader(connection.getInputStream(), StandardCharsets.UTF_8))) {
        String line = reader.readLine();
        return line == null ? null : line.trim();
      }
    } catch (Exception ignored) {
      return null;
    } finally {
      if (connection != null) connection.disconnect();
    }
  }

  // 设置返回按钮监听
  private void setButtonListener() {
    activityIpBinding.backButton.setOnClickListener(v -> finish());
  }

}
