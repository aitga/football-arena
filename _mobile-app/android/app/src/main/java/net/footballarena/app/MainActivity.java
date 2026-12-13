package net.footballarena.app;

import android.os.Bundle;
import android.view.ViewGroup;
import android.webkit.WebView;
import androidx.core.content.ContextCompat;
import androidx.swiperefreshlayout.widget.SwipeRefreshLayout;
import com.getcapacitor.BridgeActivity;
import com.getcapacitor.WebViewListener;

public class MainActivity extends BridgeActivity {

    private SwipeRefreshLayout swipeRefresh;

    @Override
    public void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        addPullToRefresh();
    }

    /** Wraps the Capacitor WebView in a SwipeRefreshLayout (pull down at the top of a page to reload). */
    private void addPullToRefresh() {
        final WebView webView = getBridge().getWebView();
        ViewGroup parent = (ViewGroup) webView.getParent();
        if (parent == null) return;

        int index = parent.indexOfChild(webView);
        ViewGroup.LayoutParams params = webView.getLayoutParams();
        parent.removeView(webView);

        swipeRefresh = new SwipeRefreshLayout(this);
        swipeRefresh.addView(webView, new ViewGroup.LayoutParams(
            ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
        parent.addView(swipeRefresh, index, params);

        swipeRefresh.setColorSchemeColors(ContextCompat.getColor(this, R.color.fa_green));
        swipeRefresh.setProgressBackgroundColorSchemeColor(ContextCompat.getColor(this, R.color.fa_background));
        // Only allow the pull gesture when the page is scrolled to the very top.
        swipeRefresh.setOnChildScrollUpCallback((p, child) -> webView.getScrollY() > 0);
        swipeRefresh.setOnRefreshListener(webView::reload);

        getBridge().addWebViewListener(new WebViewListener() {
            @Override
            public void onPageLoaded(WebView view) { stopRefreshing(); }

            @Override
            public void onReceivedError(WebView view) { stopRefreshing(); }
        });
    }

    private void stopRefreshing() {
        if (swipeRefresh != null) swipeRefresh.setRefreshing(false);
    }
}
