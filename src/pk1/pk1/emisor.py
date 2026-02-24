import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class NodoPK1(Node):
    def __init__(self):
        super().__init__('nodo_pk1')
        self.publisher_ = self.create_publisher(Float32, 'topic_distancia', 10)
        self.get_logger().info('PK1 iniciado. Escribe la distancia...')
        self.timer = self.create_timer(0.1, self.leer_teclado)

    def leer_teclado(self):
        try:
            dist = float(input("Distancia: "))
            msg = Float32()
            msg.data = dist
            self.publisher_.publish(msg)
        except ValueError:
            pass

def main(args=None):
    rclpy.init(args=args)
    rclpy.spin(NodoPK1())
    rclpy.shutdown()

if __name__ == '__main__':
    main()
