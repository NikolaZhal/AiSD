#include <iostream>
#include <vector>
#include <queue>
#include <utility>
#include <functional>

using namespace std;

using ll = long long;
const ll INF = 2009000999LL;

vector<ll> dijkstra(const vector<vector<pair<int, int>>>& graph, int start, int n) {
    vector<ll> dist(n, INF);
    dist[start] = 0;

    priority_queue<pair<ll, int>, vector<pair<ll, int>>, greater<pair<ll, int>>> pq;
    pq.push({0, start});

    while (!pq.empty()) {
        auto [cur_dist, cur_v] = pq.top();
        pq.pop();

        if (cur_dist > dist[cur_v])
            continue;

        for (auto [to, w] : graph[cur_v]) {
            ll new_dist = cur_dist + w;
            if (new_dist < dist[to]) {
                dist[to] = new_dist;
                pq.push({new_dist, to});
            }
        }
    }

    return dist;
}


int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int num;
    if (!(cin >> num)) {return 1;};

    while (num--) {
        int n, m;
        cin >> n >> m;

        vector<vector<pair<int, int>>> graph(n);

        for (int i = 0; i < m; ++i) {
            int u, v, w;
            cin >> u >> v >> w;
            if (u != v) {
                graph[u].emplace_back(v, w);
                graph[v].emplace_back(u, w);
            }
        }

        int start;
        cin >> start;

        vector<ll> dist = dijkstra(graph, start, n);

        for (int i = 0; i < n; ++i) {
            cout << dist[i] << (i + 1 < n ? ' ' : '\n');
        }
    }
    return 0;
}