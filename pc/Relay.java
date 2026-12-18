import java.io.InputStream;
import java.io.OutputStream;
import java.net.InetSocketAddress;
import java.net.ServerSocket;
import java.net.Socket;

public class Relay {
  static String target;
  static void pipe(InputStream in, OutputStream out) {
    try {
      byte[] buf = new byte[65536];
      int n;
      while ((n = in.read(buf)) > 0) out.write(buf, 0, n);
    } catch (Exception ignored) {
    }
  }
  static void handle(Socket c, int localPort, int remotePort) {
    try {
      Socket r = new Socket();
      r.connect(new InetSocketAddress(target, remotePort), 5000);
      System.out.println("CONNECT :" + localPort + " -> " + target + ":" + remotePort + " from " + c.getRemoteSocketAddress());
      System.out.flush();
      Thread t1 = new Thread(() -> { try { pipe(c.getInputStream(), r.getOutputStream()); } catch (Exception ignored) {} close(c, r); });
      Thread t2 = new Thread(() -> { try { pipe(r.getInputStream(), c.getOutputStream()); } catch (Exception ignored) {} close(c, r); });
      t1.start(); t2.start();
    } catch (Exception e) {
      System.out.println("FAIL :" + localPort + " " + e);
      try { c.close(); } catch (Exception ignored) {}
    }
  }
  static void close(Socket a, Socket b) {
    try { a.close(); } catch (Exception ignored) {}
    try { b.close(); } catch (Exception ignored) {}
  }
  static void serve(int localPort, int remotePort) throws Exception {
    ServerSocket srv = new ServerSocket();
    srv.setReuseAddress(true);
    srv.bind(new InetSocketAddress("0.0.0.0", localPort));
    System.out.println("LISTEN :" + localPort + " -> " + target + ":" + remotePort);
    System.out.flush();
    while (true) {
      Socket c = srv.accept();
      new Thread(() -> handle(c, localPort, remotePort)).start();
    }
  }
  public static void main(String[] args) throws Exception {
    target = args.length > 0 ? args[0] : "192.168.1.100";
    int[] ports = {5555, 25166};
    for (int p : ports) {
      final int lp = p;
      new Thread(() -> { try { serve(lp, lp); } catch (Exception e) { System.out.println("SERVE FAIL " + lp + " " + e); } }).start();
    }
    Thread.sleep(Long.MAX_VALUE);
  }
}
