#include <vtkm/cont/Initialize.h>

#include <vtkm/io/VTKDataSetReader.h>

#include <vtkm/filter/mesh_info/MeshQuality.h>

#include <vtkm/rendering/Actor.h>
#include <vtkm/rendering/CanvasRayTracer.h>
#include <vtkm/rendering/MapperRayTracer.h>
#include <vtkm/rendering/Scene.h>
#include <vtkm/rendering/View3D.h>

int main(int argc, char* argv[])
{
  vtkm::cont::Initialize(argc, argv, vtkm::cont::InitializeOptions::AddHelp);

  if (argc != 2)
  {
    std::cerr << "USAGE: " << argv[0] << " <file.vtk>" << std::endl;
    return 1;
  }

  // Read in a file specified in the first command line argument.
  vtkm::io::VTKDataSetReader reader(argv[1]);
  vtkm::cont::DataSet inData = reader.ReadDataSet();

  // Run the data through the elevation filter.
  vtkm::filter::mesh_info::MeshQuality cellArea;
  cellArea.SetMetric(vtkm::filter::mesh_info::CellMetric::Area);
  vtkm::cont::DataSet outData = cellArea.Execute(inData);

  // Render an image and write it out to a file.
  vtkm::rendering::Actor actor(
    outData.GetCellSet(), outData.GetCoordinateSystem(), outData.GetField("area"));

  vtkm::rendering::Scene scene;
  scene.AddActor(actor);

  vtkm::rendering::MapperRayTracer mapper;

  vtkm::rendering::CanvasRayTracer canvas(1280, 1024);

  vtkm::rendering::View3D view(scene, mapper, canvas);

  view.Paint();

  view.SaveAs("image.png");
 
  std::cout << "Wrote image.png" << std::endl;
   
  return 0;
}
