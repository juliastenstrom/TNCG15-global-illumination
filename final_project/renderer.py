import numpy as np
from ray import Ray
from objects import Sphere, Triangle
from PIL import Image, ImageEnhance
from materials import mirror, lambertian
from tqdm import tqdm


def blocked_ray(ray, distance, objects):
    for object in objects:
        t = object.intersect(ray)

        if t is not None and 1e-4 < t < distance - 1e-4:
            return True
    return False


def shadow_ray(p, light):
    direction = light - p
    distance = np.linalg.norm(direction)
    direction = direction/distance
    orig = p + 1e-4 * direction
    ray = Ray(origin=orig, direction=direction)
    return ray, distance

def light_ray(L1, L2, L4):
    a = np.random.random()
    b = np.random.random()

    p = L1 + a *(L2 - L1) + b * (L4 - L1)
    return p

#def light_tacer(L1, L2, L4, objects):
#    light_point = light_ray(L1, L2, L4)
#    light_normal = np.array([0.0, -1.0, 0.0])
 #   light_direction = lambertian(light_normal)
   # origin = light_point + 1e-4 * light_direction
   # ray = Ray(origin=origin, direction=light_direction)

    #for bounce in range(5):
        #nearest_t = float("inf")
       # hit_object = None
    
        #for obj in objects:
         #   t = obj.intersect(ray)

           # if t is not None and t < nearest_t:
            #    nearest_t = t
              #  hit_object = obj

        # No intersection
      #  if hit_object is None:
      #      return None

      #  p = ray.origin + nearest_t * ray.direction
       # normal = hit_object.normal_at(p)
    #    if np.dot(ray.direction, normal) > 0:
     #       normal = -normal

     #   if np.any(hit_object.emission > 0):
     #       return None

     #   if hit_object.material == "lambertian":
    #        return hit_object, p, normal

     #   elif hit_object.material == "mirror":
      #      new_direction = mirror(ray.direction, normal)
     #       new_origin = p + 1e-4 * new_direction
   #         ray = Ray(origin=new_origin, direction=new_direction)

   #     else:
   #         return None
   # return None



#def connect(view, view_normal, light, light_normal, objects):

    ##direction = light - view
    #distance = np.linalg.norm(direction)

    #if distance < 1e-4:
    #    return False

    #direction = direction / distance

    # Check that both surfaces face the connection
    #if np.dot(view_normal, direction) <= 0:
   #     return False

   # if np.dot(light_normal, -direction) <= 0:
    #    return False

  #  # Check visibility
  #  ray, distance = shadow_ray(view, light)
#
 #   if blocked_ray(ray, distance, objects):
 #       return False

   # return True



#def contribution(view, light):
 #   rho0 = light.color
  #  rho1 = view.color
   # L0 = np.array([1.0, 1.0, 1.0])
   # Li = rho0 * rho1 * L0
    #return Li

def direct_light(p, normal, color, objects, L1, L2, L4):
    light = light_ray(L1,L2,L4)
    shadow, distance = shadow_ray(p, light)

    if blocked_ray(shadow, distance, objects):
        return np.zeros(3)

    #stragiht down
    light_norm = np.array([0.0,-1.0,0.0])

    cos_s = max(0.0, np.dot(normal, shadow.direction))
    cos_l = max(0.0, np.dot(light_norm, -shadow.direction))

    G = cos_s * cos_l / (distance ** 2)

    A = np.linalg.norm(np.cross(L2 - L1, L4 - L1))

    L0 = np.array([1.0,1.0,1.0])

    rho = np.asarray(color, dtype=float)

    L = (rho/np.pi) * L0 * G * A

    return L




#width och height är de som get tex 200 x 200 
#these are the rays that are sent out from the camera
def camera_rays(width, height):
    eye = np.array([0.5, 2.0, 2.0])

    delta_x = 1 / width
    delta_y = 1 / height

    rays = []
    spp = 50


    for y in range(height):
        row = []
        for x in range(width):
            pixel_rays = []

            #corners of the pixel
            x1 = np.array([1.0, 1.5 + y * delta_y, 1.5 + x * delta_x])
            x2 = np.array([1.0, 1.5 + y * delta_y, 1.5 + (x + 1) * delta_x])
            x3 = np.array([1.0, 1.5 + (y + 1) * delta_y, 1.5 + x * delta_x])
            x4 = np.array([1.0, 1.5 + (y + 1) * delta_y, 1.5 + (x + 1) * delta_x])

            for n in range(spp):
                #random values
                a = np.random.random()
                b = np.random.random()

                point = x1 + a * (x2 - x1) + b * (x3 - x1)
       
                theta = point - eye
                theta_norm = theta / np.linalg.norm(theta)

                #view ray per pixel
                ray = Ray(origin=eye, direction=theta_norm)
                pixel_rays.append(ray)
            row.append(pixel_rays)
        rays.append(row)
    return rays




#will render the final image
# 
def renderer(width, height, objects, L1, L2, L4):
    #generated rays from the camera
    rays = camera_rays(width, height)

    #empty image
    image = np.zeros((height, width, 3))

    #take out every ray
    for y in tqdm(range(height), desc="Rendering", unit="row"):
        for x in range(width):
            #array empty
            pixel_color = np.zeros(3)

            for ray in rays[y][x]:
                color = np.zeros(3)

                path = []

                for bounce in range(5):

                    #take out single camera ray
                    nearest_t = float("inf")
                    hit_object = None

                    for object in objects:
                        t = object.intersect(ray)

                        if t is not None and t < nearest_t:
                            nearest_t = t
                            hit_object = object

                    if hit_object is None:
                        break

                    p = ray.origin + nearest_t * ray.direction
                    normal = hit_object.normal_at(p)
                    if np.dot(ray.direction, normal) > 0:
                        normal =-normal
                    cont = False
                    
                    
           
                    #if bounce == 0:
                     #   if np.any(hit_object.emission > 0):
                     #       color = hit_object.emission
                      #  elif hit_object.material == "lambertian":
                       #     color = direct_light(p,normal,hit_object.color,objects,L1, L2, L4)

                    if np.any(hit_object.emission > 0):
                        cont = False
                        
                    elif hit_object.material == "mirror":
                        new_direction = mirror(ray.direction, normal)
                        cont = True
                       
                    elif hit_object.material == "lambertian":
                        #russian roulette
                        rho = np.max(hit_object.color)
                        xi = np.random.random()
                        if xi <= rho:
                            new_direction = lambertian(normal)
                            cont = True

                    if bounce == 4:
                        cont = False
                    path.append((hit_object, p, normal, cont))
                    if not cont:
                        break
                    

                    new_origin = p + 1e-4 * new_direction
                    ray = Ray(origin=new_origin, direction=new_direction)

              

                L = np.zeros(3)

                for hit_object, p, normal, cont in reversed(path):
                    if np.any(hit_object.emission > 0):
                        L = hit_object.emission
                    elif hit_object.material == "mirror":
                        pass
                    elif hit_object.material == "lambertian":
                        L_dir = direct_light(
                            p,
                            normal,
                            hit_object.color,
                            objects,
                            L1,
                            L2,
                            L4
                        )

                        if cont:
                            q = np.max(hit_object.color)

                            if q > 0:
                                L_view = (hit_object.color / q) * L
                            else:
                                L_view = np.zeros(3)

                            L = L_dir + L_view
                            

                        else:
                            L = L_dir 

                pixel_color += L
                    
            
            pixel_color /= len(rays[y][x])
            image[height - 1 - y, x] = pixel_color


    max_value = np.max(image)
    if max_value > 0:
        image = image/ ( max_value)

    #image = np.sqrt(np.clip(image, 0, 1))
    image = np.power(np.clip(image, 0, 1), 0.4)
    image = (image * 255.9).astype(np.uint8)

    img = Image.fromarray(image, "RGB")
    img.save("rendered_scene.png")
    img.show()
    
    return image
