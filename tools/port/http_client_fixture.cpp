// Host-only transport for the actual device branch of NetworkToolRequest.
#include <algorithm>
#include <cassert>
#include <cstring>
#include <memory>
#include <string>

#define LOG_ERR(...) ((void)0)
#define makeUniqueNoThrow std::make_unique
struct {
  bool connected = true;
  bool stationConnected(const char*) const { return connected; }
} RADIO;
unsigned millis() { return 0; }
enum { ESP_OK, HTTP_METHOD_GET, HTTP_METHOD_POST };
void esp_crt_bundle_attach() {}
struct esp_http_client_config_t {
  const char* url;
  int method, timeout_ms, buffer_size, buffer_size_tx;
  void (*crt_bundle_attach)();
  bool disable_auto_redirect, keep_alive_enable;
};
struct Transport {
  std::string reply, sent;
  size_t cursor = 0;
  int opened = 0, cleaned = 0, method = 0, length = 0;
  bool stalled = false, header = false, cleanupError = false;
} fake;
using esp_http_client_handle_t = Transport*;
Transport* esp_http_client_init(esp_http_client_config_t* config) {
  assert(config->disable_auto_redirect && config->crt_bundle_attach == esp_crt_bundle_attach);
  fake.method = config->method;
  ++fake.opened;
  return &fake;
}
int esp_http_client_set_header(Transport*, const char* key, const char* value) {
  fake.header = !strcmp(key, "Content-Type") && !strcmp(value, "text/plain; charset=utf-8");
  return ESP_OK;
}
int esp_http_client_open(Transport*, int length) {
  fake.length = length;
  return ESP_OK;
}
int esp_http_client_write(Transport*, const char* data, int size) {
  int n = std::min(size, 17);
  fake.sent.append(data, n);
  return n;
}
int esp_http_client_fetch_headers(Transport*) { return int(fake.reply.size()); }
int esp_http_client_get_status_code(Transport*) { return 200; }
bool esp_http_client_is_complete_data_received(Transport*) { return fake.cursor == fake.reply.size(); }
int esp_http_client_read(Transport*, char* data, int size) {
  if (fake.stalled) return 0;
  int n = std::min({size, 31, int(fake.reply.size() - fake.cursor)});
  fake.reply.copy(data, n, fake.cursor);
  fake.cursor += n;
  return n;
}
int esp_http_client_cleanup(Transport*) {
  ++fake.cleaned;
  return fake.cleanupError ? -1 : ESP_OK;
}

#include "NetworkToolRequest.cpp"

int main() {
  NetworkToolRequest::Result result;
  auto send = [&](const char* url, const char* body = nullptr) {
    return NetworkToolRequest::send("fixture", url, body, result);
  };
  std::string url = "https://example.invalid/";
  url.resize(256, 'a');
  for (auto bad : {"", "https://", "ftp://example.invalid", "http://a b", "https://a@b", "http://a%20b"})
    assert(!send(bad));
  assert(!send((url + "x").c_str()));
  assert(!send(url.c_str(), std::string(513, 'x').c_str()));
  RADIO.connected = false;
  assert(!send(url.c_str()));
  RADIO.connected = true;
  assert(fake.opened == 0);

  const std::string body(512, 'p');
  fake.reply = std::string("A\0\n\xFF", 4);
  assert(send(url.c_str(), body.c_str()));
  assert(fake.method == HTTP_METHOD_POST && fake.header && fake.length == 512 && fake.sent == body);
  assert(result.status == 200 && result.bytes == 4 && !strcmp(result.body, "A  ?") && fake.cleaned == 1);
  for (int size : {0, 1023, 1024, 1025}) {
    fake = {};
    fake.reply.assign(size, 'z');
    assert(send(url.c_str()));
    assert(fake.method == HTTP_METHOD_GET && !fake.header && fake.cleaned == 1);
    assert(result.bytes == std::min<size_t>(size, 1024) && result.truncated == (size > 1024));
    assert(result.body[result.bytes] == 0 && fake.reply.substr(0, result.bytes) == result.body);
  }
  assert(!send("") && !result.status && !result.bytes && !result.body[0] && !result.truncated);
  fake = {};
  fake.reply = "pending";
  fake.stalled = true;
  assert(!send(url.c_str()) && fake.cleaned == 1);
  fake = {};
  fake.cleanupError = true;
  assert(!send(url.c_str()) && fake.cleaned == 1);
}
