# Project: Behavioral Cloning for a self-driving car

![alt](../../static/sdc.png)

## Description
In this project you are asked to teach a car how to drive all by itself. For this we are going to use a simulated environment.

In order to teach our car how to drive we are going to use a technique called **behavioral cloning**. For this you are going to collect data on how a human (e.g. you) is driving the car in the simulator. With this data you can then train a machine learning model.

## Your job

* Use the simulator to collect data of good human driving behavior (as described below)
* Develop a model which predicts the steering angle of the car given the center camera image (we will set the throttle to a constant for the moment). If you are adventurous you can also try to predict the throttle. However you then have to also adapt the `drive.py` file which you need for testing your model
* After training your model with tensorflow.keras you should save it to a h5-file as described in our sessions (input of the network should be a single camera image and output the steering angle)
* Use the model to drive the vehicle autonomously around the first track in the simulator (see section about `drive.py` below on how to do this). The vehicle should remain on the road for an entire loop around the track.
* Write a short presentation which describes your solution (ideally with a short video of your car driving, see e.g. below)


## Simulator
The simulator we are going to use was built by [Udacity](https://www.udacity.com/) and is freely available on [Github](https://github.com/udacity/self-driving-car-sim). Please download the simulator for your operating system via one of the following links:

* [Windows](https://s3-us-west-1.amazonaws.com/udacity-selfdrivingcar/Term1-Sim/term1-simulator-windows.zip)
* [Mac](https://s3-us-west-1.amazonaws.com/udacity-selfdrivingcar/Term1-Sim/term1-simulator-mac.zip)
* [Linux](https://s3-us-west-1.amazonaws.com/udacity-selfdrivingcar/Term1-Sim/term1-simulator-linux.zip)

Once you unzipped the simulator you should be able to start it and be greeted by the following screen

![alt](../../static/sim_1.png)

The simulator comes with two modes:

* TRAINING MODE: For recording data of a human driving the car
* AUTONOUMUS MODE: For testing your trained model

You can also select from two different tracks. Once click on TRAINING MODE oder AUTONOMOUS MODE you should see a screen similar to this one:

![alt](../../static/sim_2.png)

Our simulator car comes equipped with three cameras at the front of the car.

## Collecting data
In order to collect driving data, start the simulator in "TRAINING MODE" and hit the "RECORD" button on the top right. Then drive for some time and stop the recording. The simulator will then start collecting the data and save it to the folder you specified. You should then find the following output in the chosen folder:

```
[YOUR-FOLDER]
    |-- IMG
    |-- driving_log.csv
```

The file `driving_log.csv` contains information about your drive. You can find there for each second of your drive the following data:

| Number of column | Datatype | Info                                        |
| ---------------- | -------- | ------------------------------------------- |
| 0                | str      | Path to image from center camera of the car |
| 1                | str      | Path to image from left camera of the car   |
| 2                | str      | Path to image from right camera of the car  |
| 3                | float    | Steering angle (+: right, -: left)          |
| 4                | float    | Throttle                                    |
| 5                | float    | Brake                                       |
| 6                | float    | Speed                                       |


The subfolder `IMG` contains the camera snapshots from above. These should look as follows:

<div style="float:left; margin-right:10px">
<p>Left camera</p>
<img src="../../static/left_1.jpg" width="200">
</div>

<div style="float:left; margin-right:10px">
<p>Center camera</p>
<img src="../../static/center_1.jpg" width="200">
</div>

<div>
<p>Right camera</p>
<img src="../../static/right_1.jpg" width="200">
</div>

The left/right camera has thereby an angle if -/+ 0.2 to the center camera.


## Testing your model
You can test your model as follows:

* Start the simulator in AUTONOMOUS MODE
* Use the python script `drive.py` as described below

### drive.py
Usage of drive.py requires you have saved the trained model as an h5 file, i.e. model.h5. Once the model has been saved, it can be used with drive.py using this command:
```
python drive.py model.h5
```

The above command will load the trained model and use the model to make predictions on individual images in real-time and send the predicted angle back to the server via a websocket connection.

> Note: There is known local system's setting issue with replacing "," with "." when > using drive.py. When this happens it can make predicted steering values clipped to > max/min values. If this occurs, a known fix for this is to add "export LANG=en_US.> utf8" to the bashrc file.


### Saving a video of the autonomous agent
```
python drive.py model.h5 run1
```
The fourth argument, run1, is the directory in which to save the images seen by the agent. If the directory already exists, it'll be overwritten.

The image file name is a timestamp of when the image was seen. This information is used by video.py to create a chronological video of the agent driving.

### video.py
```
python video.py run1
```
Creates a video based on images found in the run1 directory. The name of the video will be the name of the directory followed by '.mp4', so, in this case the video will be run1.mp4. Optionally, one can specify the FPS (frames per second) of the video:
```
python video.py run1 --fps 48
```
Will run the video at 48 FPS. The default FPS is 60.


## Tips and Tricks

### Data collection
* In order to get a smoother steering angle you can try to use the mouse control
* Quite there will simply be a steering angle of 0. Be sure to collect diverse data or correct for it, during data preprocessing
* Collect data for various "problematic" situations, e.g. driving to the boundary of the track, etc.
* Maybe you can exchange data with the other teams and thereby get a hold on more data
* Be sure to make a short EDA of your data (distribution of steering angles, etc.)

### Data preprocessing
* Only a small part of the camera image is often needed to make the correct steering angle decision. Maybe you can crop your images to a smaller region in order to make the input for the model smaller
* Maybe you can augment your input images. Be sure to also transform the steering angle if your transformation changes it
* Maybe you can also use the images from the left/right camera for training. How would you have to correct the steering angle if you use these images

### Model training
* Transfer learning will probably not work that good on this problem. Maybe you can train an image regressor from scratch
* Which loss function is appropriate for a regression problem?
* If have no idea for an appropriate archicture, maybe you can try this one developed by Nvidia

<img src="../../static/nvidia.png">