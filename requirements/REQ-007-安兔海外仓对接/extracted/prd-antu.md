# 安兔对接问题沟通清单

只有获取token接口需要携带X-Sign签名校验，其余所有接口仅需使用Authorization鉴权即可。
Demo：
import org.apache.commons.codec.digest.HmacUtils;
import org.springframework.http.*;
import org.springframework.web.client.RestTemplate;
import java.util.HashMap;
import java.util.Map;
import java.util.UUID;
/**
 * OAuth Token 获取示例
 */
public class OpenApiTest {
    private static final String APP_KEY = "ak_test_20240101";
    private static final String APP_SECRET = "sk_test_abcdef1234567890";
    private static final String BASE_URL = "https://antuapi.siyuxq.com";
    public static void main(String[] args) {
        try {
            String timestamp = String.valueOf(System.currentTimeMillis() / 1000);
            String nonce = UUID.randomUUID().toString().replace("-", "");
            StringBuilder signBuilder = new StringBuilder();
            signBuilder.append("appKey=").append(APP_KEY);
            signBuilder.append("&nonce=").append(nonce);
            signBuilder.append("&timestamp=").append(timestamp);
            String signParams = signBuilder.toString();
            System.out.println("========== 签名参数 ==========");
            System.out.println("签名字符串: " + signParams);
            String sign = HmacUtils.hmacSha256Hex(APP_SECRET, signParams);
            System.out.println("签名结果: " + sign);
            String url = BASE_URL + "/openapi/oauth/token";
            HttpHeaders headers = new HttpHeaders();
            headers.setContentType(MediaType.APPLICATION_JSON);
            headers.set("X-App-Key", APP_KEY);
            headers.set("X-Timestamp", timestamp);
            headers.set("X-Nonce", nonce);
            headers.set("X-Sign", sign);
            headers.set("X-Sign-Type", "HMAC-SHA256");
            Map<String, String> body = new HashMap<>();
            body.put("grantType", "client_credentials");
            HttpEntity<Map<String, String>> request = new HttpEntity<>(body, headers);
            System.out.println("\n========== 发送请求 ==========");
            System.out.println("URL: " + url);
            System.out.println("Headers: " + headers);
            System.out.println("Body: " + body);
            RestTemplate restTemplate = new RestTemplate();
            ResponseEntity<String> response = restTemplate.exchange(url, HttpMethod.POST, request, String.class);
            System.out.println("\n========== 响应结果 ==========");
            System.out.println("Status: " + response.getStatusCode());
            System.out.println("Body: " + response.getBody());
        } catch (Exception e) {
            System.out.println("\n========== 异常 ==========");
            e.printStackTrace();
        }
    }
}
[IMAGE]
[IMAGE]
不需要传入任何用户参数，用户参数会和AppKey关联
目前refresh_token是30天后过期，刷新token接口/openapi/oauth/refresh
安兔会在sku前面加上客户/公司代码，例如A001—sku1
5、针对海外仓系统内已存在的 SKU，需要双方约定专属响应码 / 响应信息，我方识别到该标识即可判定可进行 SKU 绑定。同时支持部分字段静默更新，烦请单独列明允许静默更新的字段范围。
6、产品基础信息更新接口：若我方请求中未对部分字段传值，海外仓是否会清空该字段在海外仓内已存在的原有数据？此点需要重点明确说明。
为对字段传值会保留之前的数据
receivingType为入库类型，分两种类型，一种是中转收货（中转仓收货），另一种是自发收货（直接海外仓收货），参数值（1=中转代发，2=自发头程）
deliveryMethod为交货方式，分两种类型，一种是自送（客户自己送到仓库），另一种是揽收（安兔安排收获），参数值（1=自送，2=揽收）
logisticsProduct为物流产品，通过/openapi/logistics-product/list来获取
inboundOrderStatus为入库单状态，1=提交，2=提交并审核，提交之后可以进行修改，提交并审核后则不可以修改，提交并审核才算成功创建入库单
boxSerialNumber为箱号，由客户填写，我方暂无要求
packageType为包装类型（1=自带包装，2=非自带包装），由客户决定，默认为1
boxInventoryType为箱库存类型（1=以箱为准，2=以仓库为准，3=标准区，4=暂缓区）。由客户选择，默认为3
14、仓库查询接口/openapi/warehouse/list，查询仓库接口/openapi/warehouse/list，我们是不是只需要给用户展示标准仓库就可以了，中转仓库不需要展示，目前我们是需要跟我们的仓库进行映射绑定的，但没有区分中转仓和标准仓
15、库存查询接口/openapi/inventory/list中，totalStock是否等于availableStock + pendingOutboundStock？我方需要区分可用库存、占用库存，应对应接口哪两个字段取值？
totalStock = availableStock（可用库存） + pendingShelvesStock（待上架库存） + pendingOutboundStock（待出库库存），availableStock为可用库存，占用库存是什么库存？待出库库存吗？
30天, 每次刷新时：旧的 access_token 和 refresh_token 都会被撤销返回全新的 access_token (新的30分钟有效期)，返回全新的 refresh_token (新的30天有效期)
可以通过/openapi/oauth/verify接口来验证，{
    "msg": "Token无效或已过期",
    "code": 401
}
18、订单创建相关疑问：
- mode字段可选值submit（创建并提交）、approve（创建并审核），我方应传入哪个值？
- recipientIdNumber收件人证件号（必填），具体指代哪类证件编号？
- transportMethod运输方式 ID（必填），是否为物流渠道 ID？
- 接口缺少- 运单号- 相关字段；
- 其余未列明字段是否存在格式、字符长度等限制要求。
- Submit（创建并提交，创建后还可以修改信息），approve（创建并审核，创建后不可修改），approve才算成功创建订单，
19、订单列表查询接口中，state订单状态枚举值不全，目前文档仅标注 3 种：1 = 待审核、2 = 计费中、3 = 待发货，请补充完整全部枚举。
20、订单拦截接口为同步返回还是异步返回？拦截状态2（拦截成功）与4（已直接废弃）效果是否一致，均可判定为订单撤回成功？若接口返回拦截中状态，暂无后续查询拦截进度的渠道，且订单列表接口未返回拦截状态字段，该如何跟踪订单拦截结果？接口返回示例：
json
{
    "msg": "拦截请求已提交",
    "code": 200,
    "data": {
        "interceptId": 5,
        "orderNo": "A007-260408-0001",
        "interceptStatus": 4 // 1拦截中,2拦截成功 ,3拦截失败,4已直接废弃
    }}
21、目前暂无 Webhook 回调相关对接文档与配置，请问贵司暂未开放 Webhook 能力吗？