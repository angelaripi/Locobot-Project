package com.example.botbridge

import MqttHelper
import android.content.Intent
import android.os.Bundle
import android.util.Log
import android.widget.Button
import androidx.activity.ComponentActivity


class CallActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.call_activity)

        // Inizializzazione MQTT Helper
        val mqttHelper = MqttHelper(applicationContext, "tcp://192.168.0.116:1883")
        mqttHelper.connect()
        try {
            val button = findViewById<Button>(R.id.button)
            button.setOnClickListener {
                Log.d("MQTT", "Button 1 clicked")
                mqttHelper.publishMessage("hi robot", 1, "connection/topic")
                val intent = Intent(this, SecondActivity::class.java)
                startActivity(intent)
                // qua ora passo subito alla pagina della scelta ma vorrei che il robot mandasse un messaggio e all'arrivo cambiasse pagina
            }
        }catch (e: Exception) {
                Log.e("MQTT", "Error in button setup: ${e.message}")
        }
    }
}