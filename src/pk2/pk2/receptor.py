import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class NodoPK2(Node):
    def __init__(self):
        super().__init__('nodo_pk2')
        self.subscription = self.create_subscription(Float32, 'topic_distancia', self.callback, 10)

    def callback(self, msg):
        distancia = msg.data
        if distancia < 5.0:
            self.get_logger().error(f'¡ALERTA OBSTÁCULO! Distancia: {distancia}')
        else:
            self.get_logger().info(f'Camino despejado: {distancia}')

def main(args=None):
    rclpy.init(args=args)
    rclpy.spin(NodoPK2())
    rclpy.shutdown()

if __name__ == '__main__':
    main()
