
import com.jcraft.jsch.ChannelExec
import com.jcraft.jsch.JSch
import com.jcraft.jsch.Session
import java.io.InputStream

class SSHManager {
    private var session: Session? = null

    @Throws(Exception::class)
    fun connect(username: String, password: String, host: String, port: Int) {
        val jsch = JSch()
        session = jsch.getSession(username, host, port).apply {
            setPassword(password)
            setConfig("StrictHostKeyChecking", "no")
            connect()
        }
    }

    @Throws(Exception::class)
    fun sendCommand(command: String): String {
        val channel = session?.openChannel("exec") as? ChannelExec
        channel?.run {
            setCommand(command + "\n")

            val inputStream: InputStream = getInputStream()
            connect()

            val outputBuffer = StringBuilder()
            val tmp = ByteArray(1024)
            while (true) {
                while (inputStream.available() > 0) {
                    val i = inputStream.read(tmp, 0, 1024)
                    if (i < 0) break
                    outputBuffer.append(String(tmp, 0, i))
                }
                if (isClosed) {
                    if (inputStream.available() > 0) continue
                    break
                }
            }
            disconnect()
            return outputBuffer.toString()
        }
        return ""
    }

    fun disconnect() {
        session?.disconnect()
    }
}
