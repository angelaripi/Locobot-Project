
import android.content.Context
import android.util.Log
import org.eclipse.paho.android.service.MqttAndroidClient
import org.eclipse.paho.client.mqttv3.IMqttActionListener
import org.eclipse.paho.client.mqttv3.IMqttDeliveryToken
import org.eclipse.paho.client.mqttv3.IMqttToken
import org.eclipse.paho.client.mqttv3.MqttCallbackExtended
import org.eclipse.paho.client.mqttv3.MqttClient
import org.eclipse.paho.client.mqttv3.MqttConnectOptions
import org.eclipse.paho.client.mqttv3.MqttException
import org.eclipse.paho.client.mqttv3.MqttMessage

class MqttHelper(context: Context, serverUri: String) {
    private var mqttAndroidClient: MqttAndroidClient = MqttAndroidClient(context, serverUri, MqttClient.generateClientId())

    init {
        mqttAndroidClient.setCallback(object : MqttCallbackExtended {
            override fun connectComplete(reconnect: Boolean, serverURI: String) {
                println("Connected to: $serverURI")
            }

            override fun connectionLost(cause: Throwable) {
                println("The Connection was lost.")
            }

            override fun messageArrived(topic: String, message: MqttMessage) {
                println("Incoming message: " + message.toString())
            }

            override fun deliveryComplete(token: IMqttDeliveryToken) {
            }
        })
    }

    fun connect() {
        try {
            val mqttConnectOptions = MqttConnectOptions()
            mqttConnectOptions.isAutomaticReconnect = true
            mqttConnectOptions.isCleanSession = false
            mqttConnectOptions.connectionTimeout = 10  // Timeout di 10 secondi

            mqttAndroidClient.connect(mqttConnectOptions, null, object : IMqttActionListener {
                override fun onSuccess(asyncActionToken: IMqttToken) {
                    Log.d("MQTT Connection", "Successfully connected")
                }

                override fun onFailure(asyncActionToken: IMqttToken, exception: Throwable) {
                    Log.e("MQTT Connection", "Failed to connect: ${exception.message}", exception)
                }
            })
        } catch (e: MqttException) {
            e.printStackTrace()
        }
    }

    fun publishMessage(message: String, qos: Int, topic: String) {
        try {
            val mqttMessage = MqttMessage()
            mqttMessage.payload = message.toByteArray()
            mqttMessage.qos = qos
            mqttAndroidClient.publish(topic, mqttMessage)
            println("Message Published")
        } catch (e: MqttException) {
            System.err.println("Error Publishing: " + e.message)
            e.printStackTrace()
        }
    }
    fun disconnect() {
        if (mqttAndroidClient.isConnected) {
            mqttAndroidClient.disconnect()
            println("Disconnected from MQTT Broker")
        }
    }
}
