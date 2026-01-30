package com.example.botbridge

import MqttHelper
import android.content.Intent
import android.os.Bundle
import android.util.Log
import android.widget.Button
import androidx.activity.ComponentActivity

class WaitActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_wait)

        // Inizializzazione MQTT Helper
        val mqttHelper = MqttHelper(applicationContext, "tcp://192.168.0.116:1883")
        mqttHelper.connect()
        val button = findViewById<Button>(R.id.button1)
        button.setOnClickListener {
            val intent = Intent(this, SecondActivity::class.java)
            startActivity(intent)
            // qua ora passo subito alla pagina della scelta ma vorrei che il robot mandasse un messaggio e all'arrivo cambiasse pagina
        }
        try {
            val button1 = findViewById<Button>(R.id.button)
            button1.setOnClickListener {
                Log.d("MQTT", "Button 1 clicked")
                mqttHelper.publishMessage("fine", 1, "connection/topic")
                val intent = Intent(this, MainActivity::class.java)
                startActivity(intent)
                // qua ora passo subito alla pagina della scelta ma vorrei che il robot mandasse un messaggio e all'arrivo cambiasse pagina
            }
        }catch (e: Exception) {
            Log.e("MQTT", "Error in button setup: ${e.message}")
        }
    }
}